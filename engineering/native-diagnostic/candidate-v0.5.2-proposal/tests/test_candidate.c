#define _GNU_SOURCE
#include "../src/aura_core.h"

#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <sys/socket.h>
#include <sys/types.h>
#include <unistd.h>

static unsigned passed;
static unsigned failed;

#define CHECK(name, condition) do { \
    if (condition) { \
        printf("TEST_PASS %s\n", (name)); \
        passed++; \
    } else { \
        printf("TEST_FAIL %s\n", (name)); \
        failed++; \
    } \
} while (0)

static int checked_path_join(char *out, size_t size, const char *base,
                             const char *leaf)
{
    char joined[PATH_MAX];
    size_t base_length;
    size_t leaf_length;
    size_t total;
    if (out == NULL || base == NULL || leaf == NULL || size == 0)
        return -1;
    base_length = strlen(base);
    leaf_length = strlen(leaf);
    if (size < 2 || base_length > size - 2 ||
        leaf_length > size - base_length - 2 ||
        base_length > sizeof(joined) - 2 ||
        leaf_length > sizeof(joined) - base_length - 2) {
        out[0] = '\0';
        return -1;
    }
    total = base_length + 1 + leaf_length + 1;
    memcpy(joined, base, base_length);
    joined[base_length] = '/';
    memcpy(joined + base_length + 1, leaf, leaf_length + 1);
    memcpy(out, joined, total);
    return 0;
}

static int make_dirs(const char *path)
{
    char copy[PATH_MAX];
    size_t i;
    size_t n = strlen(path);
    if (n == 0 || n >= sizeof(copy))
        return -1;
    memcpy(copy, path, n + 1);
    for (i = 1; i <= n; i++) {
        if (copy[i] == '/' || copy[i] == '\0') {
            char saved = copy[i];
            copy[i] = '\0';
            if (copy[0] != '\0' && mkdir(copy, 0700) != 0 && errno != EEXIST)
                return -1;
            copy[i] = saved;
        }
    }
    return 0;
}

static int write_text(const char *path, const char *text)
{
    FILE *file;
    int result;
    file = fopen(path, "we");
    if (file == NULL)
        return -1;
    result = fputs(text, file);
    if (fclose(file) != 0 || result == EOF)
        return -1;
    return 0;
}

static int read_equals(const char *path, const char *expected)
{
    char buf[256];
    FILE *file = fopen(path, "re");
    size_t n;
    if (file == NULL)
        return 0;
    n = fread(buf, 1, sizeof(buf) - 1, file);
    fclose(file);
    buf[n] = '\0';
    while (n > 0 && (buf[n - 1] == '\n' || buf[n - 1] == '\r'))
        buf[--n] = '\0';
    return strcmp(buf, expected) == 0;
}

static int make_zone(const char *root, const char *zone,
                     const char *type, const char *temperature,
                     int omit_temp)
{
    char path[PATH_MAX];
    if (checked_path_join(path, sizeof(path), root, zone) != 0 ||
        make_dirs(path) != 0)
        return -1;
    if (checked_path_join(path, sizeof(path), root, zone) != 0 ||
        checked_path_join(path, sizeof(path), path, "type") != 0 ||
        write_text(path, type) != 0)
        return -1;
    if (!omit_temp &&
        (checked_path_join(path, sizeof(path), root, zone) != 0 ||
         checked_path_join(path, sizeof(path), path, "temp") != 0 ||
         write_text(path, temperature) != 0))
        return -1;
    return 0;
}

static int new_root(char *out, size_t size, const char *label)
{
    char parent[PATH_MAX];
    if (checked_path_join(parent, sizeof(parent), "/tmp", "aura-v05") != 0 ||
        checked_path_join(parent, sizeof(parent), parent, label) != 0 ||
        make_dirs(parent) != 0 ||
        checked_path_join(out, size, parent, "XXXXXX") != 0)
        return -1;
    return mkdtemp(out) == NULL ? -1 : 0;
}

static int write_policy_temp(char *out, size_t size, const char *text)
{
    int fd;
    if (checked_path_join(out, size, "/tmp", "aura-policy-XXXXXX") != 0)
        return -1;
    fd = mkstemp(out);
    if (fd < 0)
        return -1;
    if (write(fd, text, strlen(text)) != (ssize_t)strlen(text)) {
        close(fd);
        return -1;
    }
    return close(fd);
}

static void tests_path_boundaries(void)
{
    char exact[10];
    char short_buffer[9];
    char oversized[PATH_MAX + 32];
    char path[PATH_MAX];
    memset(oversized, 'x', sizeof(oversized) - 1);
    oversized[sizeof(oversized) - 1] = '\0';
    CHECK("path_exact_fit_accepted", checked_path_join(exact, sizeof(exact),
          "root", "leaf") == 0 && strcmp(exact, "root/leaf") == 0);
    CHECK("path_one_byte_too_small_rejected", checked_path_join(short_buffer,
          sizeof(short_buffer), "root", "leaf") != 0 && short_buffer[0] == '\0');
    CHECK("path_oversized_base_rejected", checked_path_join(path, sizeof(path),
          oversized, "leaf") != 0 && path[0] == '\0');
}

static void tests_policy(const char *fixture, const char *blocked)
{
    struct aura_policy policy;
    char reason[128];
    char path[PATH_MAX];
    static const char duplicate[] =
        "schema=1\nboard=QEMU-TEST\nboard=QEMU-TEST\nfirmware=QEMU-ONLY\n"
        "board_limits_validated=1\nsample_period_ms=250\nmax_runtime_sec=5\n"
        "usb_ids_validated=1\nusb_vid=0xfffe\nusb_pid=1\n"
        "sensor=aura_test_cpu|80000|95000\n";
    static const char duplicate_sensor[] =
        "schema=1\nboard=QEMU-TEST\nfirmware=QEMU-ONLY\n"
        "board_limits_validated=1\nsample_period_ms=250\nmax_runtime_sec=5\n"
        "usb_ids_validated=1\nusb_vid=0xfffe\nusb_pid=1\n"
        "sensor=aura_test_cpu|80000|95000\n"
        "sensor=aura_test_cpu|81000|96000\n";
    static const char invalid_bounds[] =
        "schema=1\nboard=QEMU-TEST\nfirmware=QEMU-ONLY\n"
        "board_limits_validated=1\nsample_period_ms=10\nmax_runtime_sec=5\n"
        "usb_ids_validated=1\nusb_vid=0xfffe\nusb_pid=1\n"
        "sensor=aura_test_cpu|80000|95000\n";
    static const char candidate_production_policy[] =
        "schema=1\nboard=CPH2411\nfirmware=OOS14.0.0.640(EX01)\n"
        "board_limits_validated=1\nsample_period_ms=1000\nmax_runtime_sec=30\n"
        "usb_ids_validated=1\nusb_vid=0x1234\nusb_pid=1\n"
        "sensor=aura_test_cpu|80000|95000\n";
    char oversized_policy[16385];

    CHECK("policy_qemu_fixture_allowed", aura_policy_load(fixture, 1, &policy,
          reason, sizeof(reason)) == 0);
    CHECK("qemu_fixture_rejected_in_production", aura_policy_load(fixture, 0,
          &policy, reason, sizeof(reason)) != 0);
    CHECK("production_policy_compile_gate_default_off",
          write_policy_temp(path, sizeof(path), candidate_production_policy) == 0 &&
          aura_policy_load(path, 0, &policy, reason, sizeof(reason)) != 0 &&
          strcmp(reason, "production_policy_not_enabled") == 0);
    CHECK("unvalidated_production_policy_blocks", aura_policy_load(blocked, 0,
          &policy, reason, sizeof(reason)) != 0 &&
          strcmp(reason, "board_limits_not_validated") == 0);
    CHECK("duplicate_policy_key_rejected", write_policy_temp(path, sizeof(path),
          duplicate) == 0 && aura_policy_load(path, 1, &policy, reason,
          sizeof(reason)) != 0 && strcmp(reason, "policy_key_duplicate") == 0);
    CHECK("duplicate_sensor_rule_rejected", write_policy_temp(path, sizeof(path),
          duplicate_sensor) == 0 && aura_policy_load(path, 1, &policy, reason,
          sizeof(reason)) != 0);
    CHECK("sample_period_bound_enforced", write_policy_temp(path, sizeof(path),
          invalid_bounds) == 0 && aura_policy_load(path, 1, &policy, reason,
          sizeof(reason)) != 0 && strcmp(reason, "policy_bounds_invalid") == 0);
    memset(oversized_policy, '#', sizeof(oversized_policy) - 1);
    oversized_policy[sizeof(oversized_policy) - 1] = '\0';
    CHECK("policy_file_size_limit_enforced",
          write_policy_temp(path, sizeof(path), oversized_policy) == 0 &&
          aura_policy_load(path, 1, &policy, reason, sizeof(reason)) != 0 &&
          strcmp(reason, "policy_size_invalid") == 0);
}

static void tests_thermal(const char *fixture)
{
    struct aura_policy policy;
    struct aura_thermal_sample sample;
    char policy_reason[128];
    char reason[128];
    char root[PATH_MAX];
    char path[PATH_MAX];

    CHECK("thermal_test_policy_loads", aura_policy_load(fixture, 1, &policy,
          policy_reason, sizeof(policy_reason)) == 0);

    if (new_root(root, sizeof(root), "thermal-ok") == 0 &&
        make_zone(root, "thermal_zone0", "aura_test_cpu\n", "42000\n", 0) == 0)
        CHECK("thermal_healthy_sample", aura_sample_thermal(root, &policy, &sample,
              reason, sizeof(reason)) == AURA_THERMAL_HEALTHY &&
              sample.zones_seen == 1 && sample.maximum_mC == 42000);
    else
        CHECK("thermal_healthy_sample", 0);

    if (new_root(root, sizeof(root), "thermal-warning") == 0 &&
        make_zone(root, "thermal_zone0", "aura_test_cpu\n", "80000\n", 0) == 0)
        CHECK("thermal_warning_limit", aura_sample_thermal(root, &policy, &sample,
              reason, sizeof(reason)) == AURA_THERMAL_WARNING);
    else
        CHECK("thermal_warning_limit", 0);

    if (new_root(root, sizeof(root), "thermal-trip") == 0 &&
        make_zone(root, "thermal_zone0", "aura_test_cpu\n", "95000\n", 0) == 0)
        CHECK("thermal_critical_limit_trips", aura_sample_thermal(root, &policy,
              &sample, reason, sizeof(reason)) == AURA_THERMAL_TRIP &&
              strcmp(reason, "thermal_critical_limit_reached") == 0);
    else
        CHECK("thermal_critical_limit_trips", 0);

    if (new_root(root, sizeof(root), "thermal-sentinel") == 0 &&
        make_zone(root, "thermal_zone0", "aura_test_cpu\n", "-40000\n", 0) == 0)
        CHECK("thermal_sentinel_rejected", aura_sample_thermal(root, &policy,
              &sample, reason, sizeof(reason)) == AURA_THERMAL_FAULT &&
              strcmp(reason, "thermal_value_invalid_or_sentinel") == 0);
    else
        CHECK("thermal_sentinel_rejected", 0);

    if (new_root(root, sizeof(root), "thermal-missing-temp") == 0 &&
        make_zone(root, "thermal_zone0", "aura_test_cpu\n", "", 1) == 0)
        CHECK("thermal_missing_value_rejected", aura_sample_thermal(root, &policy,
              &sample, reason, sizeof(reason)) == AURA_THERMAL_FAULT);
    else
        CHECK("thermal_missing_value_rejected", 0);

    if (new_root(root, sizeof(root), "thermal-unknown") == 0 &&
        make_zone(root, "thermal_zone0", "unmapped_sensor\n", "42000\n", 0) == 0)
        CHECK("thermal_unmapped_zone_rejected", aura_sample_thermal(root, &policy,
              &sample, reason, sizeof(reason)) == AURA_THERMAL_FAULT &&
              strcmp(reason, "thermal_type_unmapped") == 0);
    else
        CHECK("thermal_unmapped_zone_rejected", 0);

    if (new_root(root, sizeof(root), "thermal-no-zones") == 0)
        CHECK("thermal_empty_tree_rejected", aura_sample_thermal(root, &policy,
              &sample, reason, sizeof(reason)) == AURA_THERMAL_FAULT &&
              strcmp(reason, "thermal_zones_missing") == 0);
    else
        CHECK("thermal_empty_tree_rejected", 0);

    if (new_root(root, sizeof(root), "thermal-missing-rule") == 0 &&
        make_zone(root, "thermal_zone0", "aura_test_cpu\n", "42000\n", 0) == 0) {
        policy.sensor_count = 2;
        memcpy(policy.sensors[1].type, "required_missing_sensor",
               sizeof("required_missing_sensor"));
        policy.sensors[1].warning_mC = 80000;
        policy.sensors[1].critical_mC = 95000;
        CHECK("configured_sensor_absence_rejected", aura_sample_thermal(root,
              &policy, &sample, reason, sizeof(reason)) == AURA_THERMAL_FAULT &&
              strcmp(reason, "configured_thermal_sensor_missing") == 0);
    } else {
        CHECK("configured_sensor_absence_rejected", 0);
    }

    CHECK("thermal_root_unavailable_fails_closed",
          checked_path_join(path, sizeof(path), root,
                            "not-a-thermal-directory") == 0 &&
          aura_sample_thermal(path, &policy, &sample, reason, sizeof(reason)) ==
              AURA_THERMAL_FAULT);

    (void)aura_policy_load(fixture, 1, &policy, policy_reason,
                           sizeof(policy_reason));
    if (new_root(root, sizeof(root), "thermal-duplicate") == 0 &&
        make_zone(root, "thermal_zone0", "aura_test_cpu\n", "42000\n", 0) == 0 &&
        make_zone(root, "thermal_zone1", "aura_test_cpu\n", "43000\n", 0) == 0)
        CHECK("duplicate_thermal_type_rejected", aura_sample_thermal(root,
              &policy, &sample, reason, sizeof(reason)) == AURA_THERMAL_FAULT &&
              strcmp(reason, "thermal_sensor_type_duplicated") == 0);
    else
        CHECK("duplicate_thermal_type_rejected", 0);
}

static void tests_control_and_usb(const char *fixture)
{
    struct aura_policy policy;
    char reason[128];
    char response[128];
    char root[PATH_MAX];
    char path[PATH_MAX];
    int abort_requested = 0;
    char overlong[64];

    CHECK("deadline_before_limit", !aura_deadline_expired(1000, 5999, 5));
    CHECK("deadline_at_limit", aura_deadline_expired(1000, 6000, 5));
    CHECK("clock_reversal_does_not_expire", !aura_deadline_expired(1000, 900, 5));
    CHECK("udc_name_valid", aura_valid_udc_name("11201000.usb0"));
    CHECK("udc_path_traversal_rejected", !aura_valid_udc_name("../usb0"));
    CHECK("udc_empty_name_rejected", !aura_valid_udc_name(""));
    {
        char name127[128];
        char name128[129];
        memset(name127, 'u', sizeof(name127) - 1);
        name127[sizeof(name127) - 1] = '\0';
        memset(name128, 'u', sizeof(name128) - 1);
        name128[sizeof(name128) - 1] = '\0';
        CHECK("udc_127_byte_name_accepted", aura_valid_udc_name(name127));
        CHECK("udc_128_byte_name_rejected", !aura_valid_udc_name(name128));
    }

    CHECK("usb_ping_command", aura_usb_command("PING\n", response,
          sizeof(response), &abort_requested) == 0 &&
          strcmp(response, "AURA_USB=PONG\n") == 0);
    CHECK("usb_status_command", aura_usb_command("STATUS\r\n", response,
          sizeof(response), &abort_requested) == 0 &&
          strcmp(response, "AURA_USB=STATUS state=diagnostic\n") == 0);
    CHECK("usb_abort_command", aura_usb_command("ABORT\n", response,
          sizeof(response), &abort_requested) == 0 && abort_requested == 1 &&
          strcmp(response, "AURA_USB=ABORT_ACCEPTED\n") == 0);
    CHECK("usb_unknown_command_denied", aura_usb_command("SHELL\n", response,
          sizeof(response), &abort_requested) == 1 &&
          strstr(response, "DENIED") != NULL);
    memset(overlong, 'A', sizeof(overlong));
    overlong[sizeof(overlong) - 1] = '\0';
    CHECK("usb_overlong_command_denied", aura_usb_command(overlong, response,
          sizeof(response), &abort_requested) == 1);
    CHECK("startup_marker_format", aura_format_marker("PID1", "START", response,
          sizeof(response)) > 0 && strcmp(response, "AURA_PID1=START\n") == 0);
    CHECK("startup_marker_injection_rejected", aura_format_marker("PID1\nX",
          "START", response, sizeof(response)) < 0);

    CHECK("qemu_usb_policy_loads", aura_policy_load(fixture, 1, &policy,
          reason, sizeof(reason)) == 0);
    if (new_root(root, sizeof(root), "usb-ok") == 0 &&
        checked_path_join(path, sizeof(path), root, "class/udc/11201000.usb0") == 0 &&
        make_dirs(path) == 0 &&
        checked_path_join(path, sizeof(path), root, "kernel/config/usb_gadget") == 0 &&
        make_dirs(path) == 0) {
        CHECK("usb_cdc_acm_fake_configfs_setup", aura_usb_gadget_prepare(root,
              &policy, 1, reason, sizeof(reason)) == 0 &&
              strcmp(reason, "usb_cdc_acm_bound") == 0);
        CHECK("usb_vendor_id_written_to_test_backend",
              checked_path_join(path, sizeof(path), root,
                  "kernel/config/usb_gadget/aura/idVendor") == 0 &&
              read_equals(path, "0xfffe"));
        CHECK("usb_binds_only_selected_udc",
              checked_path_join(path, sizeof(path), root,
                  "kernel/config/usb_gadget/aura/UDC") == 0 &&
              read_equals(path, "11201000.usb0"));
        CHECK("usb_existing_gadget_not_overwritten", aura_usb_gadget_prepare(root,
              &policy, 1, reason, sizeof(reason)) != 0 &&
              strcmp(reason, "usb_gadget_name_already_in_use") == 0);
    } else {
        CHECK("usb_cdc_acm_fake_configfs_setup", 0);
        CHECK("usb_vendor_id_written_to_test_backend", 0);
        CHECK("usb_binds_only_selected_udc", 0);
        CHECK("usb_existing_gadget_not_overwritten", 0);
    }

    if (new_root(root, sizeof(root), "usb-no-udc") == 0 &&
        checked_path_join(path, sizeof(path), root, "class/udc") == 0 &&
        make_dirs(path) == 0 &&
        checked_path_join(path, sizeof(path), root, "kernel/config/usb_gadget") == 0 &&
        make_dirs(path) == 0) {
        CHECK("usb_missing_udc_fails_closed", aura_usb_gadget_prepare(root,
              &policy, 1, reason, sizeof(reason)) != 0 &&
              strcmp(reason, "usb_udc_missing_or_ambiguous") == 0);
    } else {
        CHECK("usb_missing_udc_fails_closed", 0);
    }

    if (new_root(root, sizeof(root), "usb-multiple-udc") == 0 &&
        checked_path_join(path, sizeof(path), root, "class/udc/a") == 0 &&
        make_dirs(path) == 0 &&
        checked_path_join(path, sizeof(path), root, "class/udc/b") == 0 &&
        make_dirs(path) == 0 &&
        checked_path_join(path, sizeof(path), root, "kernel/config/usb_gadget") == 0 &&
        make_dirs(path) == 0) {
        CHECK("usb_ambiguous_udc_fails_closed", aura_usb_gadget_prepare(root,
              &policy, 1, reason, sizeof(reason)) != 0 &&
              strcmp(reason, "usb_multiple_udc_ambiguous") == 0);
    } else {
        CHECK("usb_ambiguous_udc_fails_closed", 0);
    }

    {
        char long_udc[129];
        char udc_parent[PATH_MAX];
        char gadget[PATH_MAX];
        int prepared = 0;
        memset(long_udc, 'u', sizeof(long_udc) - 1);
        long_udc[sizeof(long_udc) - 1] = '\0';
        if (new_root(root, sizeof(root), "usb-long-udc") == 0 &&
            checked_path_join(udc_parent, sizeof(udc_parent), root,
                              "class/udc") == 0 && make_dirs(udc_parent) == 0 &&
            checked_path_join(path, sizeof(path), udc_parent, long_udc) == 0 &&
            make_dirs(path) == 0 &&
            checked_path_join(path, sizeof(path), root,
                              "kernel/config/usb_gadget") == 0 &&
            make_dirs(path) == 0) {
            prepared = aura_usb_gadget_prepare(root, &policy, 1, reason,
                                               sizeof(reason));
            if (checked_path_join(gadget, sizeof(gadget), root,
                    "kernel/config/usb_gadget/aura") != 0)
                prepared = 0;
            CHECK("usb_oversized_udc_rejected_before_binding", prepared != 0 &&
                  strcmp(reason, "usb_udc_name_too_long") == 0 &&
                  access(gadget, F_OK) != 0);
        } else {
            CHECK("usb_oversized_udc_rejected_before_binding", 0);
        }
    }
}

static void tests_bounded_usb_write(void)
{
    int pipe_fd[2] = {-1, -1};
    int sockets[2] = {-1, -1};
    int flags;
    int send_buffer = 1024;
    char received[8] = {0};
    char full[65536];
    ssize_t count;
    memset(full, 'X', sizeof(full));
    if (pipe(pipe_fd) == 0) {
        flags = fcntl(pipe_fd[1], F_GETFL);
        if (flags >= 0)
            (void)fcntl(pipe_fd[1], F_SETFL, flags | O_NONBLOCK);
        CHECK("bounded_usb_write_complete", aura_write_fd_bounded(
              pipe_fd[1], "PING\n", 5, 100) == 0);
        count = read(pipe_fd[0], received, sizeof(received));
        CHECK("bounded_usb_write_payload", count == 5 &&
              memcmp(received, "PING\n", 5) == 0);
        close(pipe_fd[0]);
        close(pipe_fd[1]);
    } else {
        CHECK("bounded_usb_write_complete", 0);
        CHECK("bounded_usb_write_payload", 0);
    }

    if (socketpair(AF_UNIX, SOCK_STREAM, 0, sockets) == 0) {
        flags = fcntl(sockets[0], F_GETFL);
        if (flags >= 0)
            (void)fcntl(sockets[0], F_SETFL, flags | O_NONBLOCK);
        (void)setsockopt(sockets[0], SOL_SOCKET, SO_SNDBUF,
                         &send_buffer, sizeof(send_buffer));
        errno = 0;
        CHECK("bounded_usb_write_backpressure_deadline", aura_write_fd_bounded(
              sockets[0], full, sizeof(full), 25) != 0 && errno == ETIMEDOUT);
        close(sockets[0]);
        close(sockets[1]);
    } else {
        CHECK("bounded_usb_write_backpressure_deadline", 0);
    }
    if (pipe(pipe_fd) == 0) {
        errno = 0;
        CHECK("bounded_usb_write_requires_nonblocking_fd",
              aura_write_fd_bounded(pipe_fd[1], "x", 1, 10) != 0 &&
              errno == EINVAL);
        close(pipe_fd[0]);
        close(pipe_fd[1]);
    } else {
        CHECK("bounded_usb_write_requires_nonblocking_fd", 0);
    }
}

int main(int argc, char **argv)
{
    if (argc != 3) {
        fprintf(stderr, "usage: %s QEMU_POLICY BLOCKED_POLICY\n", argv[0]);
        return 2;
    }
    tests_policy(argv[1], argv[2]);
    tests_path_boundaries();
    tests_thermal(argv[1]);
    tests_control_and_usb(argv[1]);
    tests_bounded_usb_write();
    printf("TEST_SUMMARY passed=%u failed=%u\n", passed, failed);
    return failed == 0 ? 0 : 1;
}
