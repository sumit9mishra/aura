#define _GNU_SOURCE
#include "aura_core.h"

#include <ctype.h>
#include <errno.h>
#include <fcntl.h>
#include <poll.h>
#include <signal.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mount.h>
#include <sys/prctl.h>
#include <sys/resource.h>
#include <sys/reboot.h>
#include <sys/stat.h>
#include <sys/sysmacros.h>
#include <sys/types.h>
#include <time.h>
#include <unistd.h>

#define AURA_POLICY_PATH "/etc/aura/thermal.conf"
#ifdef AURA_QEMU_SYSTEM_TEST
#define AURA_THERMAL_ROOT "/tests/sys/class/thermal"
#else
#define AURA_THERMAL_ROOT "/sys/class/thermal"
#endif
#define AURA_USB_DEVICE "/dev/ttyGS0"
#define AURA_CMD_MAX 128

static volatile sig_atomic_t abort_signal;

static void request_poweroff(const char *reason);
#ifdef AURA_QEMU_SYSTEM_TEST
static int qemu_poweroff_failure_injected(void);
#endif

static void on_signal(int signal_number)
{
    (void)signal_number;
    abort_signal = 1;
}

static void log_line(const char *format, ...)
{
    char buffer[512];
    va_list ap;
    int length;
    int kmsg;
    va_start(ap, format);
    length = vsnprintf(buffer, sizeof(buffer) - 1, format, ap);
    va_end(ap);
    if (length < 0)
        return;
    if ((size_t)length >= sizeof(buffer) - 1)
        length = (int)sizeof(buffer) - 2;
    buffer[length++] = '\n';
    (void)write(STDERR_FILENO, buffer, (size_t)length);
    kmsg = open("/dev/kmsg", O_WRONLY | O_CLOEXEC | O_NONBLOCK);
    if (kmsg >= 0) {
        char entry[520];
        int entry_length = snprintf(entry, sizeof(entry), "<6>%.*s", length,
                                    buffer);
        if (entry_length > 0 && (size_t)entry_length < sizeof(entry))
            (void)write(kmsg, entry, (size_t)entry_length);
        close(kmsg);
    }
}

static unsigned long long monotonic_ms(void)
{
    struct timespec now;
    if (clock_gettime(CLOCK_MONOTONIC, &now) != 0)
        return 0;
    return (unsigned long long)now.tv_sec * 1000ULL +
           (unsigned long long)now.tv_nsec / 1000000ULL;
}

static int ensure_character_node(const char *path, mode_t permissions,
                                 unsigned int major_number,
                                 unsigned int minor_number)
{
    struct stat status;
    dev_t expected = makedev(major_number, minor_number);
    if (lstat(path, &status) == 0)
        return S_ISCHR(status.st_mode) && status.st_rdev == expected ? 0 : -1;
    if (errno != ENOENT || mknod(path, S_IFCHR | permissions, expected) != 0)
        return -1;
    if (chmod(path, permissions) != 0)
        return -1;
    if (lstat(path, &status) != 0 || !S_ISCHR(status.st_mode) ||
        status.st_rdev != expected)
        return -1;
    return 0;
}

static int ensure_static_device_nodes(void)
{
    struct stat status;
    if ((mkdir("/dev", 0755) != 0 && errno != EEXIST) ||
        stat("/dev", &status) != 0 || !S_ISDIR(status.st_mode))
        return -1;
    if (ensure_character_node("/dev/console", 0600, 5, 1) != 0 ||
        ensure_character_node("/dev/null", 0666, 1, 3) != 0 ||
        ensure_character_node("/dev/zero", 0666, 1, 5) != 0 ||
        ensure_character_node("/dev/kmsg", 0600, 1, 11) != 0)
        return -1;
    return 0;
}

static int install_abort_handlers(void)
{
    struct sigaction action;
    memset(&action, 0, sizeof(action));
    action.sa_handler = on_signal;
    sigemptyset(&action.sa_mask);
    action.sa_flags = 0;
    if (sigaction(SIGTERM, &action, NULL) != 0 ||
        sigaction(SIGINT, &action, NULL) != 0 ||
        sigaction(SIGHUP, &action, NULL) != 0 ||
        sigaction(SIGQUIT, &action, NULL) != 0)
        return -1;
    return 0;
}

static void setup_console(void)
{
    int fd = open("/dev/console", O_RDWR | O_NOCTTY | O_CLOEXEC);
    if (fd < 0)
        return;
    (void)dup2(fd, STDIN_FILENO);
    (void)dup2(fd, STDOUT_FILENO);
    (void)dup2(fd, STDERR_FILENO);
    if (fd > STDERR_FILENO)
        close(fd);
}

static int mount_one(const char *source, const char *target, const char *type,
                     unsigned long flags, const char *options, int required)
{
    if (mount(source, target, type, flags, options) == 0 || errno == EBUSY)
        return 0;
    if (!required)
        return -1;
    log_line("AURA_FAULT=mount_failed target=%s errno=%d", target, errno);
    return -1;
}

static int setup_filesystems(void)
{
    (void)mkdir("/proc", 0555);
#ifdef AURA_QEMU_SYSTEM_TEST
    if (mount_one("proc", "/proc", "proc",
                  MS_NOSUID | MS_NODEV | MS_NOEXEC, NULL, 1) != 0)
        return -1;
    log_line("AURA_QEMU=PROC_ONLY synthetic_sysfs=1 usb=serial_only");
    return 0;
#else
    (void)mkdir("/sys", 0555);
    (void)mkdir("/dev", 0755);
    (void)mkdir("/run", 0755);
    (void)mkdir("/sys/kernel", 0755);
    if (mount_one("proc", "/proc", "proc",
                  MS_NOSUID | MS_NODEV | MS_NOEXEC, NULL, 1) != 0 ||
        mount_one("sysfs", "/sys", "sysfs",
                  MS_NOSUID | MS_NODEV | MS_NOEXEC, NULL, 1) != 0) {
        return -1;
    }
    (void)mkdir("/sys/kernel/config", 0755);
    if (mount_one("devtmpfs", "/dev", "devtmpfs", MS_NOSUID,
                  "mode=0755", 0) == 0)
        log_line("AURA_INIT=DEVTMPFS_READY");
    else {
        if (ensure_static_device_nodes() != 0) {
            log_line("AURA_INIT=STATIC_DEVICE_NODES_FAILED errno=%d", errno);
            return -1;
        }
        log_line("AURA_INIT=DEVTMPFS_UNAVAILABLE static_nodes=verified");
    }
    if (mount_one("tmpfs", "/run", "tmpfs",
                  MS_NOSUID | MS_NODEV | MS_NOEXEC, "mode=0755,size=4m", 0) != 0)
        log_line("AURA_INIT=RUN_TMPFS_UNAVAILABLE");
    if (mount_one("configfs", "/sys/kernel/config", "configfs",
                  MS_NOSUID | MS_NODEV | MS_NOEXEC, NULL, 1) != 0)
        return -1;
    return 0;
#endif
}

static void hold_after_poweroff_failure(void)
{
    for (;;)
        (void)pause();
}

static void request_poweroff(const char *reason)
{
    int saved_errno;
    log_line("AURA_ABORT=POWER_OFF reason=%s shell=disabled", reason);
    errno = 0;
#ifdef AURA_QEMU_SYSTEM_TEST
    if (qemu_poweroff_failure_injected())
        errno = EIO;
    else
#endif
    if (reboot(RB_POWER_OFF) == 0)
        hold_after_poweroff_failure();
    saved_errno = errno;
    log_line("AURA_ABORT=POWER_OFF_FAILED errno=%d manual_action=hold_power_plus_volume_up_10s",
             saved_errno);
    hold_after_poweroff_failure();
}

static void enforce_deadline(unsigned long long started,
                             unsigned limit_seconds, const char *stage)
{
    unsigned long long now = monotonic_ms();
    if (abort_signal)
        request_poweroff("abort_signal_during_initialization");
    if (now == 0 || now < started)
        request_poweroff("monotonic_clock_invalid_during_initialization");
    if (aura_deadline_expired(started, now, limit_seconds)) {
        log_line("AURA_INIT=DEADLINE_EXCEEDED stage=%s elapsed_ms=%llu",
                 stage, now - started);
        request_poweroff("initialization_or_diagnostic_deadline_reached");
    }
}

static enum aura_thermal_result sample_thermal_with_budget(
    const struct aura_policy *policy, struct aura_thermal_sample *sample,
    char *reason, size_t reason_size, unsigned long long *duration_ms)
{
    unsigned long long before = monotonic_ms();
    unsigned long long after;
    enum aura_thermal_result result;
    if (before == 0) {
        (void)snprintf(reason, reason_size, "%s", "thermal_clock_unavailable");
        return AURA_THERMAL_FAULT;
    }
    result = aura_sample_thermal(AURA_THERMAL_ROOT, policy, sample,
                                 reason, reason_size);
    after = monotonic_ms();
    if (after == 0 || after < before) {
        (void)snprintf(reason, reason_size, "%s", "thermal_clock_invalid");
        return AURA_THERMAL_FAULT;
    }
    *duration_ms = after - before;
    if (*duration_ms > policy->sample_period_ms) {
        (void)snprintf(reason, reason_size, "%s", "thermal_read_window_exceeded");
        return AURA_THERMAL_FAULT;
    }
    return result;
}

static void apply_limits(void)
{
    struct rlimit limit;
    umask(0077);
    limit.rlim_cur = limit.rlim_max = 0;
    (void)setrlimit(RLIMIT_CORE, &limit);
    limit.rlim_cur = limit.rlim_max = 128;
    (void)setrlimit(RLIMIT_NOFILE, &limit);
    limit.rlim_cur = limit.rlim_max = 32;
    (void)setrlimit(RLIMIT_NPROC, &limit);
    (void)prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
    (void)clearenv();
    (void)setenv("PATH", "/nonexistent", 1);
    (void)setenv("HOME", "/nonexistent", 1);
    (void)setenv("LANG", "C", 1);
}

#ifndef AURA_QEMU_SYSTEM_TEST
static int write_usb(int fd, const char *message)
{
    return aura_write_fd_bounded(fd, message, strlen(message), 1000);
}

static int open_usb_with_deadline(void)
{
    unsigned long long started = monotonic_ms();
    unsigned long long deadline;
    if (started == 0) {
        errno = EIO;
        return -1;
    }
    deadline = started + 3000ULL;
    for (;;) {
        int fd = open(AURA_USB_DEVICE, O_RDWR | O_NOCTTY | O_NONBLOCK | O_CLOEXEC);
        if (fd >= 0)
            return fd;
        if (errno != ENOENT && errno != ENODEV && errno != EBUSY)
            return -1;
        {
            unsigned long long now = monotonic_ms();
            int wait_ms;
            int waited;
            if (now == 0 || now >= deadline) {
                errno = ETIMEDOUT;
                return -1;
            }
            wait_ms = (int)(deadline - now);
            if (wait_ms > 100)
                wait_ms = 100;
            waited = poll(NULL, 0, wait_ms);
            if (waited < 0 && errno != EINTR)
                return -1;
            if (abort_signal) {
                errno = EINTR;
                return -1;
            }
        }
    }
}

static int handle_usb_lines(int fd, char *pending, size_t *used,
                            int *abort_requested)
{
    char incoming[64];
    ssize_t count = read(fd, incoming, sizeof(incoming));
    ssize_t i;
    if (count < 0 && (errno == EAGAIN || errno == EWOULDBLOCK))
        return 0;
    if (count < 0 && errno == EINTR && !abort_signal)
        return 0;
    if (count <= 0)
        return -1;
    for (i = 0; i < count; i++) {
        char response[96];
        if (incoming[i] == '\n') {
            int command_abort = 0;
            int command_result;
            pending[*used] = '\0';
            command_result = aura_usb_command(pending, response,
                                              sizeof(response), &command_abort);
            if (command_result < 0 || write_usb(fd, response) != 0)
                return -1;
            if (command_abort)
                *abort_requested = 1;
            *used = 0;
            continue;
        }
        if (incoming[i] == '\r')
            continue;
        if (!isprint((unsigned char)incoming[i])) {
            static const char denied[] = "AURA_USB=DENIED invalid_byte\n";
            if (write_usb(fd, denied) != 0)
                return -1;
            *used = 0;
            continue;
        }
        if (*used + 1 >= AURA_CMD_MAX) {
            static const char denied[] = "AURA_USB=DENIED line_too_long\n";
            if (write_usb(fd, denied) != 0)
                return -1;
            *used = 0;
            continue;
        }
        pending[(*used)++] = incoming[i];
    }
    return 0;
}
#else
static int qemu_cmdline_has(const char *wanted)
{
    FILE *file = fopen("/proc/cmdline", "re");
    char command_line[2048];
    char *save = NULL;
    char *token;
    int found = 0;
    if (file == NULL)
        return 0;
    if (fgets(command_line, sizeof(command_line), file) != NULL) {
        for (token = strtok_r(command_line, " \t\r\n", &save);
             token != NULL; token = strtok_r(NULL, " \t\r\n", &save)) {
            if (strcmp(token, wanted) == 0) {
                found = 1;
                break;
            }
        }
    }
    fclose(file);
    return found;
}

static int qemu_abort_injected(void)
{
    return qemu_cmdline_has("aura.test=abort");
}

static int qemu_signal_abort_injected(void)
{
    if (!qemu_cmdline_has("aura.test=signal-abort"))
        return 0;
    return raise(SIGTERM);
}

static int qemu_startup_delay_injected(void)
{
    if (!qemu_cmdline_has("aura.test=startup-delay"))
        return 0;
    return poll(NULL, 0, 6000) < 0 ? -1 : 1;
}

static int qemu_poweroff_failure_injected(void)
{
    return qemu_cmdline_has("aura.test=poweroff-fail");
}
#endif

int main(void)
{
    struct aura_policy policy;
    struct aura_thermal_sample sample;
    char reason[128];
#ifndef AURA_QEMU_SYSTEM_TEST
    char pending[AURA_CMD_MAX];
    size_t pending_used = 0;
#endif
    unsigned long long started;
    unsigned long long last_sample;
    unsigned long long sample_duration_ms = 0;
#ifndef AURA_QEMU_SYSTEM_TEST
    int usb_fd;
    int abort_requested = 0;
#endif
    enum aura_thermal_result thermal;

    if (getpid() != 1) {
        static const char rejected[] = "AURA_INIT=REJECT_NOT_PID1 status=125\n";
        (void)write(STDERR_FILENO, rejected, sizeof(rejected) - 1);
        _exit(125);
    }
    started = monotonic_ms();
    if (started == 0) {
        (void)write(STDERR_FILENO, "AURA_FAULT=monotonic_clock_unavailable\n", 39);
        request_poweroff("monotonic_clock_unavailable");
    }
    if (install_abort_handlers() != 0)
        request_poweroff("abort_handler_install_failed");
    if (ensure_static_device_nodes() != 0)
        request_poweroff("static_device_nodes_unavailable");
    setup_console();
    log_line("AURA_INIT=STATIC_DEVICE_NODES_READY");
    log_line("AURA_PID1=START pid=%ld", (long)getpid());
    apply_limits();
    log_line("AURA_INIT=STARTUP_DEADLINE seconds=120 abort_handlers=ready");
    enforce_deadline(started, 120, "pre_filesystems");

    if (setup_filesystems() != 0)
        request_poweroff("mandatory_filesystem_or_configfs_failed");
    enforce_deadline(started, 120, "filesystems");
#ifdef AURA_QEMU_SYSTEM_TEST
    if (qemu_startup_delay_injected() < 0)
        request_poweroff("test_startup_delay_failed");
#endif
#ifdef AURA_QEMU_SYSTEM_TEST
    if (aura_policy_load(AURA_POLICY_PATH, 1, &policy,
#else
    if (aura_policy_load(AURA_POLICY_PATH, 0, &policy,
#endif
                         reason, sizeof(reason)) != 0) {
        log_line("AURA_THERMAL=POLICY_REJECTED reason=%s", reason);
        request_poweroff(reason);
    }
    enforce_deadline(started, policy.max_runtime_sec, "policy_loaded");
    thermal = sample_thermal_with_budget(&policy, &sample, reason,
                                         sizeof(reason), &sample_duration_ms);
    if (thermal == AURA_THERMAL_FAULT || thermal == AURA_THERMAL_TRIP) {
        log_line("AURA_THERMAL=ABORT result=%s reason=%s",
                 thermal == AURA_THERMAL_TRIP ? "TRIP" : "FAULT", reason);
        request_poweroff(reason);
    }
    enforce_deadline(started, policy.max_runtime_sec, "thermal_preflight");
    log_line("AURA_THERMAL=PREFLIGHT_PASS zones=%zu max_mC=%ld sensor=%s sample_read_window_ms=%llu",
             sample.zones_seen, sample.maximum_mC, sample.maximum_type,
             sample_duration_ms);
    if (thermal == AURA_THERMAL_WARNING)
        log_line("AURA_THERMAL=WARNING reason=%s", reason);

#ifdef AURA_QEMU_SYSTEM_TEST
    log_line("AURA_USB=QEMU_SERIAL_ONLY");
    log_line("AURA_PID1=DIAGNOSTIC_READY transport=serial shell=disabled root_exec=disabled");
    if (qemu_abort_injected())
        request_poweroff("test_abort_injected");
    if (qemu_signal_abort_injected())
        request_poweroff("test_signal_injection_failed");
#else
    if (aura_usb_gadget_prepare("/sys", &policy, 0,
                                reason, sizeof(reason)) != 0) {
        log_line("AURA_USB=SETUP_FAILED reason=%s", reason);
        request_poweroff(reason);
    }
    enforce_deadline(started, policy.max_runtime_sec, "usb_gadget_setup");
    usb_fd = open_usb_with_deadline();
    if (usb_fd < 0) {
        log_line("AURA_USB=DEVICE_MISSING errno=%d", errno);
        request_poweroff("usb_tty_open_failed");
    }
    if (write_usb(usb_fd, "AURA_USB=READY commands=PING,STATUS,ABORT\n") != 0) {
        log_line("AURA_USB=READY_MARKER_WRITE_FAILED errno=%d", errno);
        request_poweroff("usb_ready_marker_write_failed");
    }
    enforce_deadline(started, policy.max_runtime_sec, "usb_ready");
    log_line("AURA_PID1=DIAGNOSTIC_READY shell=disabled root_exec=disabled");
#endif

    last_sample = monotonic_ms();
    if (last_sample == 0 || last_sample < started)
        request_poweroff("monotonic_clock_invalid_after_startup");
    for (;;) {
#ifndef AURA_QEMU_SYSTEM_TEST
        struct pollfd pfd;
#endif
        unsigned long long now = monotonic_ms();
        unsigned long long runtime_limit_ms =
            (unsigned long long)policy.max_runtime_sec * 1000ULL;
        unsigned long long elapsed_ms;
        int timeout_ms;
        int poll_result;
        if (now == 0 || now < started)
            request_poweroff("monotonic_clock_lost");
        if (abort_signal)
            request_poweroff("abort_requested");
#ifndef AURA_QEMU_SYSTEM_TEST
        if (abort_requested)
            request_poweroff("abort_requested");
#endif
        if (aura_deadline_expired(started, now, policy.max_runtime_sec))
            request_poweroff("diagnostic_deadline_reached");
        elapsed_ms = now - started;
        if (now - last_sample >= policy.sample_period_ms) {
            thermal = sample_thermal_with_budget(&policy, &sample, reason,
                                                 sizeof(reason), &sample_duration_ms);
            if (thermal == AURA_THERMAL_FAULT || thermal == AURA_THERMAL_TRIP) {
                log_line("AURA_THERMAL=ABORT result=%s reason=%s",
                         thermal == AURA_THERMAL_TRIP ? "TRIP" : "FAULT", reason);
                request_poweroff(reason);
            }
            log_line("AURA_THERMAL=SAMPLE zones=%zu max_mC=%ld sensor=%s result=%s sample_read_window_ms=%llu",
                     sample.zones_seen, sample.maximum_mC, sample.maximum_type,
                     thermal == AURA_THERMAL_WARNING ? "WARNING" : "OK",
                     sample_duration_ms);
            last_sample = monotonic_ms();
            if (last_sample == 0 || last_sample < now)
                request_poweroff("monotonic_clock_invalid_after_thermal_sample");
        }
        timeout_ms = (int)policy.sample_period_ms;
        if (runtime_limit_ms - elapsed_ms < (unsigned long long)timeout_ms)
            timeout_ms = (int)(runtime_limit_ms - elapsed_ms);
#ifdef AURA_QEMU_SYSTEM_TEST
        poll_result = poll(NULL, 0, timeout_ms);
        if (poll_result < 0 && errno != EINTR)
            request_poweroff("qemu_serial_poll_failed");
#else
        pfd.fd = usb_fd;
        pfd.events = POLLIN;
        pfd.revents = 0;
        poll_result = poll(&pfd, 1, timeout_ms);
        if (poll_result < 0 && errno != EINTR)
            request_poweroff("usb_poll_failed");
        if (poll_result > 0 && (pfd.revents & POLLIN) != 0 &&
            handle_usb_lines(usb_fd, pending, &pending_used,
                             &abort_requested) != 0)
            request_poweroff("usb_transport_read_or_response_failed");
        if (poll_result > 0 && (pfd.revents & (POLLERR | POLLHUP | POLLNVAL)) != 0)
            request_poweroff("usb_transport_lost");
#endif
    }
}
