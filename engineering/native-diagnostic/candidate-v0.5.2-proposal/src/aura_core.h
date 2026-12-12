#ifndef AURA_CORE_H
#define AURA_CORE_H

#include <stddef.h>

#define AURA_MAX_SENSORS 64
#define AURA_TYPE_MAX 96
#define AURA_BOARD_MAX 32
#define AURA_FIRMWARE_MAX 64

struct aura_sensor_rule {
    char type[AURA_TYPE_MAX];
    long warning_mC;
    long critical_mC;
};

struct aura_policy {
    char board[AURA_BOARD_MAX];
    char firmware[AURA_FIRMWARE_MAX];
    unsigned sample_period_ms;
    unsigned max_runtime_sec;
    unsigned board_limits_validated;
    unsigned usb_ids_validated;
    unsigned usb_vid;
    unsigned usb_pid;
    size_t sensor_count;
    struct aura_sensor_rule sensors[AURA_MAX_SENSORS];
};

enum aura_thermal_result {
    AURA_THERMAL_FAULT = -1,
    AURA_THERMAL_TRIP = -2,
    AURA_THERMAL_HEALTHY = 0,
    AURA_THERMAL_WARNING = 1
};

struct aura_thermal_sample {
    size_t zones_seen;
    long maximum_mC;
    char maximum_type[AURA_TYPE_MAX];
};

int aura_policy_load(const char *path, int allow_qemu_fixture,
                     struct aura_policy *out, char *reason, size_t reason_size);
enum aura_thermal_result aura_sample_thermal(const char *thermal_root,
                                              const struct aura_policy *policy,
                                              struct aura_thermal_sample *sample,
                                              char *reason, size_t reason_size);
int aura_deadline_expired(unsigned long long started_ms,
                          unsigned long long now_ms, unsigned limit_sec);
int aura_write_fd_bounded(int fd, const void *data, size_t length,
                          unsigned timeout_ms);
int aura_valid_udc_name(const char *name);
int aura_usb_command(const char *line, char *response, size_t response_size,
                     int *abort_requested);
int aura_usb_gadget_prepare(const char *sys_root,
                            const struct aura_policy *policy,
                            int create_regular_test_attributes,
                            char *reason, size_t reason_size);
int aura_format_marker(const char *name, const char *value,
                       char *out, size_t out_size);

#endif
