#!/usr/bin/env python
"""Source-level safety-contract checks; not a substitute for compilation/tests."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = (ROOT / "src" / "aura_core.c").read_text(encoding="utf-8")
INIT = (ROOT / "src" / "aura_init.c").read_text(encoding="utf-8")
TESTS = (ROOT / "tests" / "test_candidate.c").read_text(encoding="utf-8")
BUILD = (ROOT / "scripts" / "build_and_test.sh").read_text(encoding="utf-8")
BLOCKED = (ROOT / "config" / "thermal.conf.cph2411-blocked").read_text(encoding="utf-8")
QEMU = (ROOT / "config" / "thermal.conf.qemu-only").read_text(encoding="utf-8")
QEMU_RUNNER = (ROOT / "scripts" / "qemu_system_pid1_acceptance.sh").read_text(encoding="utf-8")

checks = [
    ("no_shell_fork_or_exec_calls",
     not re.search(r"\b(fork|vfork|execve|execv|execl|system|popen)\s*\(",
                   CORE + "\n" + INIT)),
    ("production_policy_compile_gate_default_off",
     "#define AURA_ENABLE_CPH2411_POLICY 0" in CORE and
     "-DAURA_ENABLE_CPH2411_POLICY=0" in BUILD),
    ("bounded_policy_runtime_max_120s",
     "out->max_runtime_sec > 120" in CORE and
     "aura_deadline_expired(started, now, policy.max_runtime_sec)" in INIT),
    ("operator_abort_and_poweroff_path",
     'strcmp(command, "ABORT")' in CORE and
     "reboot(RB_POWER_OFF)" in INIT),
    ("usb_commands_are_allowlisted",
     all(f'strcmp(command, "{command}")' in CORE
         for command in ("PING", "STATUS", "ABORT")) and
     "AURA_USB=DENIED" in CORE),
    ("watchdog_not_opened_or_claimed",
     "watchdog" not in CORE.lower() + INIT.lower()),
    ("production_template_is_blocked",
     "board_limits_validated=0" in BLOCKED and
     "usb_ids_validated=0" in BLOCKED and "sensor=" not in BLOCKED),
    ("qemu_fixture_separated_from_device_identity",
     "board=QEMU-TEST" in QEMU and "firmware=QEMU-ONLY" in QEMU and
     "board=CPH2411" not in QEMU and
     "firmware=OOS14.0.0.640(EX01)" not in QEMU),
    ("fault_injection_cases_present",
     all(token in TESTS for token in ("thermal_critical_limit_trips",
                                      "thermal_sentinel_rejected",
                                      "usb_missing_udc_fails_closed",
                                      "usb_ambiguous_udc_fails_closed"))),
    ("checked_test_path_boundaries",
     "checked_path_join" in TESTS and
     all(token in TESTS for token in ("path_exact_fit_accepted",
                                      "path_one_byte_too_small_rejected",
                                      "path_oversized_base_rejected")) and
     "snprintf(path" not in TESTS),
    ("oversized_udc_rejected_before_bind",
     "usb_udc_name_too_long" in CORE and
     "strnlen(entry->d_name, sizeof(udc_name))" in CORE and
     "usb_oversized_udc_rejected_before_binding" in TESTS),
    ("qemu_pid1_keeps_test_policy_isolated",
     "AURA_QEMU_SYSTEM_TEST" in INIT and
     "AURA_USB=QEMU_SERIAL_ONLY" in INIT and
     "-DAURA_ENABLE_CPH2411_POLICY=0" in BUILD),
    ("qemu_full_system_acceptance_is_bounded_and_fault_injected",
     'timeout --signal=TERM --kill-after=2s "${timeout_sec}s"' in QEMU_RUNNER and
     all(f'run_case {case} ' in QEMU_RUNNER for case in
         ("healthy", "overheat", "missing-temp", "bad-policy", "abort",
          "startup-delay", "signal-abort", "poweroff-fail"))),
    ("non_pid1_is_rejected_before_side_effects",
     INIT[INIT.index("int main(void)"):].index("if (getpid() != 1)") <
     INIT[INIT.index("int main(void)"):].index("ensure_static_device_nodes()") and
     "_exit(125)" in INIT and "REJECT_NOT_PID1" in INIT),
    ("initialization_is_inside_monotonic_runtime_budget",
     "started = monotonic_ms()" in INIT and
     "enforce_deadline(started, policy.max_runtime_sec" in INIT and
     "runtime_limit_ms - elapsed_ms" in INIT),
    ("usb_writes_are_bounded_and_checked",
     "aura_write_fd_bounded" in CORE and
     "return aura_write_fd_bounded(fd, message, strlen(message), 1000);" in INIT and
     "usb_transport_read_or_response_failed" in INIT),
    ("thermal_policy_and_zone_scan_are_bounded",
     "AURA_POLICY_MAX_BYTES 16384" in CORE and
     "thermal_zone_scan_limit_exceeded" in CORE and
     "thermal_sensor_type_duplicated" in CORE),
    ("cross_compiler_variable_expansion_is_correct",
     "${CROSS}gcc --version" in BUILD and "$CROSSgcc" not in BUILD),
    ("format_truncation_warning_remains_enabled",
     "-Wformat-truncation=2" in BUILD and "-Werror" in BUILD),
]

failed = 0
for name, ok in checks:
    print(f"{'CONTRACT_PASS' if ok else 'CONTRACT_FAIL'} {name}")
    failed += not ok
print(f"CONTRACT_SUMMARY passed={len(checks) - failed} failed={failed}")
raise SystemExit(1 if failed else 0)
