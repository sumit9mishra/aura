# Phase 27 — Connectivity results
Status: PARTIAL dependency/stock inventory; native NOT TESTED.

Live Android loads wlan_drv_gen4m_6895, wmt_chrdev_wifi_connac2, bt_drv_6895, btif_drv, conninfra, connadp, connfem, mddp and cfg80211. Existing modules.dep confirms WLAN depends on wificapcenter/connfem/mddp/WMT and shared conninfra/connadp plus modem/power/throttling providers; BT depends on btif/connfem and shared infrastructure. Connectivity is not a self-contained two-module load.

Evidence: ../logs/modules.dep and fresh ../logs/AURA_Phase27_LoadedModules_20261209.txt. These records do not prove firmware availability, NVRAM access policy, native driver probe, Wi-Fi scan/association or Bluetooth HCI functionality. No firmware or calibration write, scan, association or BT control occurred. Native functionality remains downstream of protected physical Linux boot.

