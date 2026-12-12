#define _GNU_SOURCE
#include "aura_core.h"

#include <ctype.h>
#include <dirent.h>
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <poll.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <time.h>
#include <unistd.h>

#ifndef AURA_ENABLE_CPH2411_POLICY
#define AURA_ENABLE_CPH2411_POLICY 0
#endif

#define AURA_POLICY_MAX_BYTES 16384

static void set_reason(char *dst, size_t size, const char *reason)
{
    size_t length;
    if (dst == NULL || size == 0 || reason == NULL)
        return;
    length = strlen(reason);
    if (length >= size)
        length = size - 1;
    memcpy(dst, reason, length);
    dst[length] = '\0';
}

static int join_path(char *out, size_t size, const char *a, const char *b);

static char *trim(char *s)
{
    char *end;
    while (isspace((unsigned char)*s))
        s++;
    end = s + strlen(s);
    while (end > s && isspace((unsigned char)end[-1]))
        *--end = '\0';
    return s;
}

static int parse_unsigned(const char *s, unsigned long max, unsigned *out)
{
    char *end = NULL;
    unsigned long value;
    if (s == NULL || *s == '\0' || *s == '-' || *s == '+')
        return -1;
    errno = 0;
    value = strtoul(s, &end, 0);
    if (errno != 0 || end == s || *end != '\0' || value > max)
        return -1;
    *out = (unsigned)value;
    return 0;
}

static int parse_bool(const char *s, unsigned *out)
{
    if (strcmp(s, "0") == 0) {
        *out = 0;
        return 0;
    }
    if (strcmp(s, "1") == 0) {
        *out = 1;
        return 0;
    }
    return -1;
}

static int valid_type(const char *s)
{
    size_t i;
    size_t n = strlen(s);
    if (n == 0 || n >= AURA_TYPE_MAX)
        return 0;
    for (i = 0; i < n; i++) {
        unsigned char c = (unsigned char)s[i];
        if (!(isalnum(c) || c == '_' || c == '-' || c == '.' || c == ' '))
            return 0;
    }
    return 1;
}

static int parse_sensor(char *value, struct aura_policy *policy)
{
    char *save = NULL;
    char *type = strtok_r(value, "|", &save);
    char *warning = strtok_r(NULL, "|", &save);
    char *critical = strtok_r(NULL, "|", &save);
    char *extra = strtok_r(NULL, "|", &save);
    struct aura_sensor_rule *rule;
    char *end = NULL;
    long warn_value;
    long critical_value;
    size_t i;

    if (type == NULL || warning == NULL || critical == NULL || extra != NULL ||
        !valid_type(type) || policy->sensor_count >= AURA_MAX_SENSORS)
        return -1;
    errno = 0;
    warn_value = strtol(warning, &end, 10);
    if (errno != 0 || end == warning || *end != '\0' ||
        warn_value < 0 || warn_value > 180000)
        return -1;
    errno = 0;
    end = NULL;
    critical_value = strtol(critical, &end, 10);
    if (errno != 0 || end == critical || *end != '\0' ||
        critical_value <= warn_value || critical_value > 200000)
        return -1;
    for (i = 0; i < policy->sensor_count; i++) {
        if (strcmp(policy->sensors[i].type, type) == 0)
            return -1;
    }
    rule = &policy->sensors[policy->sensor_count++];
    memcpy(rule->type, type, strlen(type) + 1);
    rule->warning_mC = warn_value;
    rule->critical_mC = critical_value;
    return 0;
}

int aura_policy_load(const char *path, int allow_qemu_fixture,
                     struct aura_policy *out, char *reason, size_t reason_size)
{
    enum {
        SEEN_SCHEMA = 1u << 0, SEEN_BOARD = 1u << 1,
        SEEN_FIRMWARE = 1u << 2, SEEN_LIMITS = 1u << 3,
        SEEN_PERIOD = 1u << 4, SEEN_RUNTIME = 1u << 5,
        SEEN_USB_VALID = 1u << 6, SEEN_VID = 1u << 7,
        SEEN_PID = 1u << 8
    };
    FILE *file;
    struct stat policy_stat;
    char line[512];
    unsigned seen = 0;
    unsigned schema = 0;

    if (path == NULL || out == NULL) {
        set_reason(reason, reason_size, "policy_argument_invalid");
        return -1;
    }
    memset(out, 0, sizeof(*out));
    file = fopen(path, "re");
    if (file == NULL) {
        set_reason(reason, reason_size, "policy_open_failed");
        return -1;
    }
    if (fstat(fileno(file), &policy_stat) != 0 || policy_stat.st_size < 0 ||
        policy_stat.st_size > AURA_POLICY_MAX_BYTES) {
        set_reason(reason, reason_size, "policy_size_invalid");
        fclose(file);
        return -1;
    }
    while (fgets(line, sizeof(line), file) != NULL) {
        char *entry;
        char *equals;
        char *key;
        char *value;
        unsigned bit = 0;
        if (strchr(line, '\n') == NULL && !feof(file)) {
            set_reason(reason, reason_size, "policy_line_too_long");
            fclose(file);
            return -1;
        }
        entry = trim(line);
        if (*entry == '\0' || *entry == '#')
            continue;
        equals = strchr(entry, '=');
        if (equals == NULL) {
            set_reason(reason, reason_size, "policy_syntax_invalid");
            fclose(file);
            return -1;
        }
        *equals = '\0';
        key = trim(entry);
        value = trim(equals + 1);
        if (strcmp(key, "schema") == 0) {
            bit = SEEN_SCHEMA;
            if (parse_unsigned(value, 1, &schema) != 0 || schema != 1)
                goto invalid_value;
        } else if (strcmp(key, "board") == 0) {
            bit = SEEN_BOARD;
            if (strlen(value) >= sizeof(out->board))
                goto invalid_value;
            memcpy(out->board, value, strlen(value) + 1);
        } else if (strcmp(key, "firmware") == 0) {
            bit = SEEN_FIRMWARE;
            if (strlen(value) >= sizeof(out->firmware))
                goto invalid_value;
            memcpy(out->firmware, value, strlen(value) + 1);
        } else if (strcmp(key, "board_limits_validated") == 0) {
            bit = SEEN_LIMITS;
            if (parse_bool(value, &out->board_limits_validated) != 0)
                goto invalid_value;
        } else if (strcmp(key, "sample_period_ms") == 0) {
            bit = SEEN_PERIOD;
            if (parse_unsigned(value, 5000, &out->sample_period_ms) != 0)
                goto invalid_value;
        } else if (strcmp(key, "max_runtime_sec") == 0) {
            bit = SEEN_RUNTIME;
            if (parse_unsigned(value, 120, &out->max_runtime_sec) != 0)
                goto invalid_value;
        } else if (strcmp(key, "usb_ids_validated") == 0) {
            bit = SEEN_USB_VALID;
            if (parse_bool(value, &out->usb_ids_validated) != 0)
                goto invalid_value;
        } else if (strcmp(key, "usb_vid") == 0) {
            bit = SEEN_VID;
            if (parse_unsigned(value, 0xffff, &out->usb_vid) != 0)
                goto invalid_value;
        } else if (strcmp(key, "usb_pid") == 0) {
            bit = SEEN_PID;
            if (parse_unsigned(value, 0xffff, &out->usb_pid) != 0)
                goto invalid_value;
        } else if (strcmp(key, "sensor") == 0) {
            if (parse_sensor(value, out) != 0)
                goto invalid_value;
            continue;
        } else {
            set_reason(reason, reason_size, "policy_key_unknown");
            fclose(file);
            return -1;
        }
        if ((seen & bit) != 0) {
            set_reason(reason, reason_size, "policy_key_duplicate");
            fclose(file);
            return -1;
        }
        seen |= bit;
        continue;

invalid_value:
        set_reason(reason, reason_size, "policy_value_invalid");
        fclose(file);
        return -1;
    }
    if (ferror(file)) {
        set_reason(reason, reason_size, "policy_read_failed");
        fclose(file);
        return -1;
    }
    fclose(file);

    if (seen != (SEEN_SCHEMA | SEEN_BOARD | SEEN_FIRMWARE | SEEN_LIMITS |
                 SEEN_PERIOD | SEEN_RUNTIME | SEEN_USB_VALID | SEEN_VID | SEEN_PID)) {
        set_reason(reason, reason_size, "policy_required_field_missing");
        return -1;
    }
    if (out->board_limits_validated != 1) {
        set_reason(reason, reason_size, "board_limits_not_validated");
        return -1;
    }
    if (out->sample_period_ms < 250 || out->sample_period_ms > 5000 ||
        out->max_runtime_sec < 5 || out->max_runtime_sec > 120) {
        set_reason(reason, reason_size, "policy_bounds_invalid");
        return -1;
    }
    if (out->usb_ids_validated != 1 || out->usb_vid == 0 || out->usb_pid == 0) {
        set_reason(reason, reason_size, "usb_ids_not_validated");
        return -1;
    }
    if (out->sensor_count == 0) {
        set_reason(reason, reason_size, "policy_sensor_map_empty");
        return -1;
    }
    if (allow_qemu_fixture) {
        if (strcmp(out->board, "QEMU-TEST") != 0 ||
            strcmp(out->firmware, "QEMU-ONLY") != 0) {
            set_reason(reason, reason_size, "qemu_policy_identity_invalid");
            return -1;
        }
    } else {
#if !AURA_ENABLE_CPH2411_POLICY
        set_reason(reason, reason_size, "production_policy_not_enabled");
        return -1;
#else
        if (strcmp(out->board, "CPH2411") != 0 ||
            strcmp(out->firmware, "OOS14.0.0.640(EX01)") != 0) {
            set_reason(reason, reason_size, "production_policy_identity_mismatch");
            return -1;
        }
#endif
    }
    set_reason(reason, reason_size, "ok");
    return 0;
}

static int read_text_file(const char *path, char *buf, size_t size)
{
    int fd;
    ssize_t count;
    size_t used = 0;
    if (size < 2)
        return -1;
    fd = open(path, O_RDONLY | O_CLOEXEC | O_NONBLOCK);
    if (fd < 0)
        return -1;
    while (used < size - 1) {
        count = read(fd, buf + used, size - 1 - used);
        if (count < 0 && errno == EINTR)
            continue;
        if (count < 0) {
            close(fd);
            return -1;
        }
        if (count == 0)
            break;
        used += (size_t)count;
    }
    close(fd);
    if (used == size - 1)
        return -1;
    buf[used] = '\0';
    (void)trim(buf);
    return 0;
}

static int parse_sensor_value(const char *text, long *out)
{
    char *end = NULL;
    long value;
    errno = 0;
    value = strtol(text, &end, 10);
    if (errno != 0 || end == text || *end != '\0')
        return -1;
    if (value <= -40000 || value > 200000)
        return -1;
    *out = value;
    return 0;
}

static int zone_index(const char *name)
{
    const char *p;
    if (strncmp(name, "thermal_zone", 12) != 0)
        return -1;
    p = name + 12;
    if (*p == '\0')
        return -1;
    while (*p != '\0') {
        if (!isdigit((unsigned char)*p))
            return -1;
        p++;
    }
    return 0;
}

static int rule_index(const struct aura_policy *policy, const char *type)
{
    size_t i;
    for (i = 0; i < policy->sensor_count; i++) {
        if (strcmp(policy->sensors[i].type, type) == 0)
            return (int)i;
    }
    return -1;
}

enum aura_thermal_result aura_sample_thermal(const char *thermal_root,
                                              const struct aura_policy *policy,
                                              struct aura_thermal_sample *sample,
                                              char *reason, size_t reason_size)
{
    DIR *dir;
    struct dirent *entry;
    unsigned char seen[AURA_MAX_SENSORS] = {0};
    enum aura_thermal_result result = AURA_THERMAL_HEALTHY;
    size_t i;
    size_t zones_examined = 0;
    char path[PATH_MAX];
    char zone_path[PATH_MAX];

    if (thermal_root == NULL || policy == NULL || sample == NULL ||
        policy->sensor_count == 0 || policy->sensor_count > AURA_MAX_SENSORS) {
        set_reason(reason, reason_size, "thermal_arguments_invalid");
        return AURA_THERMAL_FAULT;
    }
    memset(sample, 0, sizeof(*sample));
    sample->maximum_mC = LONG_MIN;
    dir = opendir(thermal_root);
    if (dir == NULL) {
        set_reason(reason, reason_size, "thermal_root_unavailable");
        return AURA_THERMAL_FAULT;
    }
    while ((entry = readdir(dir)) != NULL) {
        char type[AURA_TYPE_MAX];
        char value_text[64];
        long value;
        int index;
        if (zone_index(entry->d_name) != 0)
            continue;
        if (++zones_examined > AURA_MAX_SENSORS) {
            set_reason(reason, reason_size, "thermal_zone_scan_limit_exceeded");
            result = AURA_THERMAL_FAULT;
            break;
        }
        if (join_path(zone_path, sizeof(zone_path), thermal_root,
                      entry->d_name) != 0 ||
            join_path(path, sizeof(path), zone_path, "type") != 0 ||
            read_text_file(path, type, sizeof(type)) != 0 || !valid_type(type)) {
            set_reason(reason, reason_size, "thermal_type_unreadable");
            result = AURA_THERMAL_FAULT;
            break;
        }
        index = rule_index(policy, type);
        if (index < 0) {
            set_reason(reason, reason_size, "thermal_type_unmapped");
            result = AURA_THERMAL_FAULT;
            break;
        }
        if (seen[index] != 0) {
            set_reason(reason, reason_size, "thermal_sensor_type_duplicated");
            result = AURA_THERMAL_FAULT;
            break;
        }
        if (join_path(path, sizeof(path), zone_path, "temp") != 0 ||
            read_text_file(path, value_text, sizeof(value_text)) != 0 ||
            parse_sensor_value(value_text, &value) != 0) {
            set_reason(reason, reason_size, "thermal_value_invalid_or_sentinel");
            result = AURA_THERMAL_FAULT;
            break;
        }
        seen[index] = 1;
        sample->zones_seen++;
        if (value > sample->maximum_mC) {
            sample->maximum_mC = value;
            memcpy(sample->maximum_type, type, strlen(type) + 1);
        }
        if (value >= policy->sensors[index].critical_mC) {
            set_reason(reason, reason_size, "thermal_critical_limit_reached");
            result = AURA_THERMAL_TRIP;
            break;
        }
        if (value >= policy->sensors[index].warning_mC)
            result = AURA_THERMAL_WARNING;
    }
    closedir(dir);
    if (result == AURA_THERMAL_FAULT || result == AURA_THERMAL_TRIP)
        return result;
    if (sample->zones_seen == 0) {
        set_reason(reason, reason_size, "thermal_zones_missing");
        return AURA_THERMAL_FAULT;
    }
    for (i = 0; i < policy->sensor_count; i++) {
        if (seen[i] == 0) {
            set_reason(reason, reason_size, "configured_thermal_sensor_missing");
            return AURA_THERMAL_FAULT;
        }
    }
    set_reason(reason, reason_size,
               result == AURA_THERMAL_WARNING ? "thermal_warning" : "thermal_ok");
    return result;
}

int aura_deadline_expired(unsigned long long started_ms,
                          unsigned long long now_ms, unsigned limit_sec)
{
    unsigned long long limit_ms = (unsigned long long)limit_sec * 1000ULL;
    return now_ms >= started_ms && now_ms - started_ms >= limit_ms;
}

int aura_write_fd_bounded(int fd, const void *data, size_t length,
                          unsigned timeout_ms)
{
    const unsigned char *bytes = (const unsigned char *)data;
    struct timespec now_ts;
    unsigned long long started_ms;
    unsigned long long deadline_ms;
    size_t offset = 0;
    int flags;
    if (fd < 0 || (data == NULL && length != 0) || length > 65536 ||
        timeout_ms == 0 || timeout_ms > 5000) {
        errno = EINVAL;
        return -1;
    }
    if (length == 0)
        return 0;
    flags = fcntl(fd, F_GETFL);
    if (flags < 0 || (flags & O_NONBLOCK) == 0) {
        errno = EINVAL;
        return -1;
    }
    if (clock_gettime(CLOCK_MONOTONIC, &now_ts) != 0) {
        errno = EIO;
        return -1;
    }
    started_ms = (unsigned long long)now_ts.tv_sec * 1000ULL +
                 (unsigned long long)now_ts.tv_nsec / 1000000ULL;
    deadline_ms = started_ms + timeout_ms;
    if (deadline_ms < started_ms) {
        errno = EOVERFLOW;
        return -1;
    }
    while (offset < length) {
        unsigned long long current_ms;
        if (clock_gettime(CLOCK_MONOTONIC, &now_ts) != 0) {
            errno = EIO;
            return -1;
        }
        current_ms = (unsigned long long)now_ts.tv_sec * 1000ULL +
                     (unsigned long long)now_ts.tv_nsec / 1000000ULL;
        if (current_ms >= deadline_ms) {
            errno = ETIMEDOUT;
            return -1;
        }
        ssize_t written = write(fd, bytes + offset, length - offset);
        if (written > 0) {
            offset += (size_t)written;
            continue;
        }
        if (written == 0) {
            errno = EIO;
            return -1;
        }
        if (errno == EINTR)
            continue;
        if (errno != EAGAIN && errno != EWOULDBLOCK)
            return -1;
        for (;;) {
            struct pollfd pfd;
            unsigned long long current_ms;
            int wait_ms;
            int ready;
            if (clock_gettime(CLOCK_MONOTONIC, &now_ts) != 0) {
                errno = EIO;
                return -1;
            }
            current_ms = (unsigned long long)now_ts.tv_sec * 1000ULL +
                         (unsigned long long)now_ts.tv_nsec / 1000000ULL;
            if (current_ms >= deadline_ms) {
                errno = ETIMEDOUT;
                return -1;
            }
            wait_ms = (int)(deadline_ms - current_ms);
            pfd.fd = fd;
            pfd.events = POLLOUT;
            pfd.revents = 0;
            ready = poll(&pfd, 1, wait_ms);
            if (ready < 0 && errno == EINTR)
                continue;
            if (ready < 0)
                return -1;
            if (ready == 0) {
                errno = ETIMEDOUT;
                return -1;
            }
            if ((pfd.revents & (POLLERR | POLLHUP | POLLNVAL)) != 0) {
                errno = EIO;
                return -1;
            }
            if ((pfd.revents & POLLOUT) != 0)
                break;
        }
    }
    return 0;
}

int aura_valid_udc_name(const char *name)
{
    const unsigned char *p = (const unsigned char *)name;
    if (name == NULL || *name == '\0' || strcmp(name, ".") == 0 ||
        strcmp(name, "..") == 0 || strlen(name) >= 128)
        return 0;
    while (*p != '\0') {
        if (!(isalnum(*p) || *p == '.' || *p == '_' || *p == '-'))
            return 0;
        p++;
    }
    return 1;
}

int aura_usb_command(const char *line, char *response, size_t response_size,
                     int *abort_requested)
{
    char command[32];
    size_t n;
    size_t i;
    if (line == NULL || response == NULL || response_size == 0 ||
        abort_requested == NULL)
        return -1;
    n = strnlen(line, sizeof(command));
    if (n == sizeof(command))
        goto denied;
    memcpy(command, line, n + 1);
    while (n > 0 && (command[n - 1] == '\n' || command[n - 1] == '\r'))
        command[--n] = '\0';
    for (i = 0; i < n; i++) {
        if (!isprint((unsigned char)command[i]))
            goto denied;
    }
    if (strcmp(command, "PING") == 0)
        return snprintf(response, response_size, "AURA_USB=PONG\n") >=
                       (int)response_size ? -1 : 0;
    if (strcmp(command, "STATUS") == 0)
        return snprintf(response, response_size, "AURA_USB=STATUS state=diagnostic\n") >=
                       (int)response_size ? -1 : 0;
    if (strcmp(command, "ABORT") == 0) {
        *abort_requested = 1;
        return snprintf(response, response_size, "AURA_USB=ABORT_ACCEPTED\n") >=
                       (int)response_size ? -1 : 0;
    }

denied:
    if (snprintf(response, response_size,
                 "AURA_USB=DENIED commands=PING,STATUS,ABORT\n") >=
        (int)response_size)
        return -1;
    return 1;
}

int aura_format_marker(const char *name, const char *value,
                       char *out, size_t out_size)
{
    size_t i;
    int n;
    if (name == NULL || value == NULL || out == NULL || out_size == 0 ||
        *name == '\0' || *value == '\0')
        return -1;
    for (i = 0; name[i] != '\0'; i++)
        if (!(isalnum((unsigned char)name[i]) || name[i] == '_'))
            return -1;
    for (i = 0; value[i] != '\0'; i++)
        if (!(isalnum((unsigned char)value[i]) || value[i] == '_' ||
              value[i] == '-' || value[i] == '.' || value[i] == ':'))
            return -1;
    n = snprintf(out, out_size, "AURA_%s=%s\n", name, value);
    return n < 0 || (size_t)n >= out_size ? -1 : n;
}

static int make_dir(const char *path, mode_t mode)
{
    if (mkdir(path, mode) == 0 || errno == EEXIST)
        return 0;
    return -1;
}

static int write_attr(const char *path, const char *value,
                      int create_regular_test_attributes)
{
    int fd;
    size_t length = strlen(value);
    ssize_t count;
    int close_result;
    if (create_regular_test_attributes) {
        fd = open(path, O_WRONLY | O_CLOEXEC | O_NONBLOCK | O_CREAT | O_TRUNC,
                  0600);
    } else {
        fd = open(path, O_WRONLY | O_CLOEXEC | O_NONBLOCK);
    }
    if (fd < 0)
        return -1;
    count = write(fd, value, length);
    close_result = close(fd);
    if (count < 0 || (size_t)count != length || close_result != 0) {
        if (count >= 0 && (size_t)count != length)
            errno = EIO;
        return -1;
    }
    return 0;
}

static int join_path(char *out, size_t size, const char *a, const char *b)
{
    char joined[PATH_MAX];
    size_t a_length;
    size_t b_length;
    size_t total;
    if (out == NULL || a == NULL || b == NULL || size == 0)
        return -1;
    a_length = strlen(a);
    b_length = strlen(b);
    if (a_length > sizeof(joined) - 2 ||
        b_length > sizeof(joined) - a_length - 2)
        return -1;
    total = a_length + 1 + b_length + 1;
    if (total > size)
        return -1;
    memcpy(joined, a, a_length);
    joined[a_length] = '/';
    memcpy(joined + a_length + 1, b, b_length + 1);
    memcpy(out, joined, total);
    return 0;
}

static int write_gadget_attribute(const char *gadget_root, const char *relative,
                                  const char *value,
                                  int create_regular_test_attributes)
{
    char path[PATH_MAX];
    if (join_path(path, sizeof(path), gadget_root, relative) != 0)
        return -1;
    return write_attr(path, value, create_regular_test_attributes);
}

int aura_usb_gadget_prepare(const char *sys_root,
                            const struct aura_policy *policy,
                            int create_regular_test_attributes,
                            char *reason, size_t reason_size)
{
    char udc_root[PATH_MAX];
    char config_root[PATH_MAX];
    char gadget_root[PATH_MAX];
    char strings_root[PATH_MAX];
    char config_dir[PATH_MAX];
    char config_strings[PATH_MAX];
    char function_dir[PATH_MAX];
    char path[PATH_MAX];
    char link_path[PATH_MAX];
    char vendor_id[16];
    char product_id[16];
    char udc_name[128] = {0};
    DIR *dir;
    struct dirent *entry;
    size_t count = 0;
    size_t udc_length;

    if (sys_root == NULL || policy == NULL || policy->usb_vid == 0 ||
        policy->usb_pid == 0 || policy->usb_ids_validated != 1) {
        set_reason(reason, reason_size, "usb_policy_unvalidated");
        return -1;
    }
    if (join_path(udc_root, sizeof(udc_root), sys_root, "class/udc") != 0 ||
        join_path(config_root, sizeof(config_root), sys_root,
                  "kernel/config/usb_gadget") != 0 ||
        join_path(gadget_root, sizeof(gadget_root), config_root, "aura") != 0) {
        set_reason(reason, reason_size, "usb_path_too_long");
        return -1;
    }
    dir = opendir(udc_root);
    if (dir == NULL) {
        set_reason(reason, reason_size, "usb_udc_class_unavailable");
        return -1;
    }
    while ((entry = readdir(dir)) != NULL) {
        if (entry->d_name[0] == '.')
            continue;
        udc_length = strnlen(entry->d_name, sizeof(udc_name));
        if (udc_length == 0 || udc_length >= sizeof(udc_name)) {
            closedir(dir);
            set_reason(reason, reason_size, "usb_udc_name_too_long");
            return -1;
        }
        if (!aura_valid_udc_name(entry->d_name)) {
            closedir(dir);
            set_reason(reason, reason_size, "usb_udc_name_invalid");
            return -1;
        }
        if (++count > 1) {
            closedir(dir);
            set_reason(reason, reason_size, "usb_multiple_udc_ambiguous");
            return -1;
        }
        memcpy(udc_name, entry->d_name, udc_length + 1);
    }
    closedir(dir);
    if (count != 1) {
        set_reason(reason, reason_size, "usb_udc_missing_or_ambiguous");
        return -1;
    }
    if (access(gadget_root, F_OK) == 0) {
        set_reason(reason, reason_size, "usb_gadget_name_already_in_use");
        return -1;
    }
    if (make_dir(gadget_root, 0755) != 0 ||
        join_path(strings_root, sizeof(strings_root), gadget_root, "strings") != 0 ||
        make_dir(strings_root, 0755) != 0 ||
        join_path(path, sizeof(path), strings_root, "0x409") != 0 ||
        make_dir(path, 0755) != 0 ||
        join_path(config_dir, sizeof(config_dir), gadget_root, "configs") != 0 ||
        make_dir(config_dir, 0755) != 0 ||
        join_path(config_dir, sizeof(config_dir), config_dir, "c.1") != 0 ||
        make_dir(config_dir, 0755) != 0 ||
        join_path(config_strings, sizeof(config_strings), config_dir, "strings") != 0 ||
        make_dir(config_strings, 0755) != 0 ||
        join_path(config_strings, sizeof(config_strings), config_strings, "0x409") != 0 ||
        make_dir(config_strings, 0755) != 0 ||
        join_path(function_dir, sizeof(function_dir), gadget_root, "functions") != 0 ||
        make_dir(function_dir, 0755) != 0 ||
        join_path(function_dir, sizeof(function_dir), function_dir, "acm.usb0") != 0 ||
        make_dir(function_dir, 0755) != 0) {
        set_reason(reason, reason_size, "usb_configfs_directory_failed");
        return -1;
    }

    (void)snprintf(vendor_id, sizeof(vendor_id), "0x%04x", policy->usb_vid);
    (void)snprintf(product_id, sizeof(product_id), "0x%04x", policy->usb_pid);
    if (write_gadget_attribute(gadget_root, "idVendor", vendor_id,
                               create_regular_test_attributes) != 0 ||
        write_gadget_attribute(gadget_root, "idProduct", product_id,
                               create_regular_test_attributes) != 0 ||
        write_gadget_attribute(gadget_root, "bcdDevice", "0x0100",
                               create_regular_test_attributes) != 0 ||
        write_gadget_attribute(gadget_root, "bcdUSB", "0x0200",
                               create_regular_test_attributes) != 0) {
        set_reason(reason, reason_size, "usb_configfs_attribute_write_failed");
        return -1;
    }
    if (join_path(path, sizeof(path), strings_root, "0x409/serialnumber") != 0 ||
        write_attr(path, "AURA-DIAG", create_regular_test_attributes) != 0 ||
        join_path(path, sizeof(path), strings_root, "0x409/manufacturer") != 0 ||
        write_attr(path, "AURA Lab", create_regular_test_attributes) != 0 ||
        join_path(path, sizeof(path), strings_root, "0x409/product") != 0 ||
        write_attr(path, "AURA Diagnostic", create_regular_test_attributes) != 0 ||
        join_path(path, sizeof(path), config_dir, "MaxPower") != 0 ||
        write_attr(path, "100", create_regular_test_attributes) != 0 ||
        join_path(path, sizeof(path), config_dir, "bmAttributes") != 0 ||
        write_attr(path, "0x80", create_regular_test_attributes) != 0 ||
        join_path(path, sizeof(path), config_strings, "0x409/configuration") != 0 ||
        write_attr(path, "AURA CDC diagnostic", create_regular_test_attributes) != 0) {
        set_reason(reason, reason_size, "usb_configfs_attribute_write_failed");
        return -1;
    }

    if (join_path(link_path, sizeof(link_path), config_dir, "acm.usb0") != 0 ||
        symlink("../../functions/acm.usb0", link_path) != 0) {
        set_reason(reason, reason_size, "usb_function_link_failed");
        return -1;
    }
    if (join_path(path, sizeof(path), gadget_root, "UDC") != 0 ||
        write_attr(path, udc_name, create_regular_test_attributes) != 0) {
        set_reason(reason, reason_size, "usb_udc_bind_failed");
        return -1;
    }
    set_reason(reason, reason_size, "usb_cdc_acm_bound");
    return 0;
}
