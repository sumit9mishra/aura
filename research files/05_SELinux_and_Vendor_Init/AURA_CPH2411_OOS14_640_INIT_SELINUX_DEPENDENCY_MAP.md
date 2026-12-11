# CPH2411 OOS14 .640 Android Init and SELinux Dependency Map

**Generated:** 2026-12-10T02:14:56+00:00  
**Evidence JSON:** `/mnt/c/AURA/logs/AURA_Phase28A1_AndroidInitDependencyMap_20261210_021456.json`  
**Source tree:** `/home/sumit/AURA/experiments/phase28a1-heavy/erofs`

## Inventory

Selected files: 332; relevant init/config lines: 2671; imports: 114; `mount_all`: 8; Android service definitions: 178; SELinux files: 20; VINTF files: 74.

## Early init and mounts

- `vendor/etc/init/hw/factory_init.connectivity.rc:1` — `import /vendor/etc/init/hw/factory_init.connectivity.common.rc`
- `vendor/etc/init/hw/factory_init.project.rc:1` — `import /vendor/etc/init/hw/init.mtkgki.rc`
- `vendor/etc/init/hw/factory_init.rc:6` — `import /system_ext/etc/init/hw/vendor_init_as_system.rc`
- `vendor/etc/init/hw/factory_init.rc:7` — `import ${ro.vendor.rc}factory_init.connectivity.rc`
- `vendor/etc/init/hw/factory_init.rc:8` — `import ${ro.vendor.rc}factory_init.thp.rc`
- `vendor/etc/init/hw/factory_init.rc:9` — `import /init.environ.rc`
- `vendor/etc/init/hw/factory_init.rc:10` — `import /vendor/etc/init/trustonic.rc`
- `vendor/etc/init/hw/factory_init.rc:11` — `import ${ro.vendor.rc}init.nvdata.rc`
- `vendor/etc/init/hw/factory_init.rc:12` — `import /vendor/etc/init/microtrust.rc`
- `vendor/etc/init/hw/factory_init.rc:13` — `import /vendor/etc/init/hw/init.aee.rc`
- `vendor/etc/init/hw/factory_init.rc:14` — `import /system_ext/etc/init/hw/init.aee.rc`
- `vendor/etc/init/hw/factory_init.rc:15` — `import /vendor/etc/init/vendor.mediatek.hardware.mtkpower@1.0-service.rc`
- `vendor/etc/init/hw/factory_init.rc:16` — `import /vendor/etc/init/android.hardware.boot@1.2-service.rc`
- `vendor/etc/init/hw/factory_init.rc:17` — `import /vendor/etc/init/android.hardware.boot@1.2-service-lazy.rc`
- `vendor/etc/init/hw/factory_init.rc:18` — `import /vendor/etc/init/vendor.mediatek.hardware.thp@1.0-service.rc`
- `vendor/etc/init/hw/factory_init.rc:19` — `import /vendor/etc/init/android.hardware.health@2.1-service.rc`
- `vendor/etc/init/hw/factory_init.rc:22` — `import /vendor/etc/init/hw/init.stnfc.rc`
- `vendor/etc/init/hw/factory_init.rc:25` — `import /system/etc/init/apexd.rc`
- `vendor/etc/init/hw/factory_init.rc:26` — `import /system/etc/init/art_apex_boot_integrity.rc`
- `vendor/etc/init/hw/factory_init.rc:28` — `import /system/etc/init/vold.rc`
- `vendor/etc/init/hw/factory_init.rc:30` — `import /vendor/etc/init/hw/factory_init.project.rc`
- `vendor/etc/init/hw/factory_init.rc:31` — `import /system/etc/init/servicemanager.rc`
- `vendor/etc/init/hw/factory_init.rc:32` — `import /system/etc/init/hwservicemanager.rc`
- `vendor/etc/init/hw/factory_init.rc:33` — `import /system/etc/init/android.hidl.allocator@1.0-service.rc`
- `vendor/etc/init/hw/factory_init.rc:35` — `import ${ro.vendor.rc}multi_init.rc`
- `vendor/etc/init/hw/init.connectivity.rc:3` — `import /vendor/etc/init/hw/init_conninfra.rc`
- `vendor/etc/init/hw/init.connectivity.rc:4` — `import /vendor/etc/init/hw/init.connectivity.common.rc`
- `vendor/etc/init/hw/init.mt6895.rc:3` — `import ${ro.vendor.rc}init.connectivity.rc`
- `vendor/etc/init/hw/init.mt6895.rc:4` — `import ${ro.vendor.rc}init.mt6895.usb.rc`
- `vendor/etc/init/hw/init.mt6895.rc:5` — `import /vendor/etc/init/hw/init.project.rc`
- `vendor/etc/init/hw/init.mt6895.rc:6` — `import /system_ext/etc/init/hw/init.aee.rc`
- `vendor/etc/init/hw/init.mt6895.rc:7` — `import /FWUpgradeInit.rc`
- `vendor/etc/init/hw/init.mt6895.rc:8` — `import /vendor/etc/init/hw/init.aee.rc`
- `vendor/etc/init/hw/init.mt6895.rc:9` — `import ${ro.vendor.rc}init.volte.rc`
- `vendor/etc/init/hw/init.mt6895.rc:10` — `import ${ro.vendor.rc}init.mal.rc`
- `vendor/etc/init/hw/init.mt6895.rc:11` — `import ${ro.vendor.rc}${ro.vendor.init.sensor.rc}`
- `vendor/etc/init/hw/init.mt6895.rc:12` — `import ${ro.vendor.rc}init.cgroup.rc`
- `vendor/etc/init/hw/init.mt6895.rc:15` — `import ${ro.vendor.rc}init.modem.rc`
- `vendor/etc/init/hw/init.project.rc:1` — `import /vendor/etc/init/hw/init.mtkgki.rc`
- `vendor/etc/init/hw/meta_init.connectivity.rc:1` — `import /vendor/etc/init/hw/meta_init.connectivity.common.rc`
- `vendor/etc/init/hw/meta_init.project.rc:1` — `import /vendor/etc/init/hw/init.mtkgki.rc`
- `vendor/etc/init/hw/meta_init.rc:9` — `import /vendor/etc/init/hw/init.aee.rc`
- `vendor/etc/init/hw/meta_init.rc:10` — `import /vendor/etc/init/trustonic.rc`
- `vendor/etc/init/hw/meta_init.rc:11` — `import ${ro.vendor.rc}meta_init.connectivity.rc`
- `vendor/etc/init/hw/meta_init.rc:12` — `import /vendor/etc/init/hw/meta_init.project.rc`
- `vendor/etc/init/hw/meta_init.rc:13` — `import /vendor/etc/init/microtrust.rc`
- `vendor/etc/init/hw/meta_init.rc:14` — `import /vendor/etc/init/android.hardware.boot@1.2-service.rc`
- `vendor/etc/init/hw/meta_init.rc:15` — `import /vendor/etc/init/android.hardware.boot@1.2-service-lazy.rc`
- `vendor/etc/init/hw/meta_init.rc:16` — `import /vendor/etc/init/android.hardware.health@2.1-service.rc`
- `vendor/etc/init/hw/meta_init.rc:19` — `import /odm/etc/init/vendor_engineermode.rc`
- `vendor/etc/init/hw/meta_init.rc:22` — `import /vendor/etc/init/init.explorer_mtk.rc`
- `vendor/etc/init/hw/meta_init.rc:26` — `import /system/etc/init/apexd.rc`
- `vendor/etc/init/hw/meta_init.rc:27` — `import /system/etc/init/art_apex_boot_integrity.rc`
- `vendor/etc/init/hw/meta_init.rc:28` — `import /system/etc/init/vold.rc`
- `vendor/etc/init/hw/meta_init.rc:29` — `import /system/etc/init/servicemanager.rc`
- `vendor/etc/init/hw/meta_init.rc:30` — `import /system/etc/init/hwservicemanager.rc`
- `vendor/etc/init/hw/meta_init.rc:31` — `import /system/etc/init/android.hidl.allocator@1.0-service.rc`
- `vendor/etc/init/hw/meta_init.rc:34` — `import /odm/etc/init/vendor.oplus.hardware.biometrics.fingerprint@2.1-service.rc`
- `vendor/etc/init/hw/meta_init.rc:37` — `import ${ro.vendor.rc}multi_init.rc`
- `vendor/etc/init/hw/meta_init.rc:40` — `import ${ro.vendor.rc}meta_init.modem.rc`
- `vendor/etc/init/hw/meta_init.rc:43` — `import /odm/etc/init/vendor.oplus.hardware.biometrics.fingerprint@2.1-service.rc`
- `vendor/etc/init/hw/meta_init.rc:46` — `import /odm/etc/init/init.oplus.reserve.rc`
- `vendor/etc/init/hw/meta_init.rc:51` — `import /vendor/etc/init/init_agingtest.rc`
- `vendor/etc/init/hw/meta_init.vendor.rc:7` — `import /vendor/etc/init/android.hardware.keymaster@4.1-service.mtee.rc`
- `vendor/etc/init/hw/meta_init.vendor.rc:8` — `import /vendor/etc/init/android.hardware.security.keymint-service.trustonic.rc`
- `vendor/etc/init/hw/meta_init.vendor.rc:9` — `import /vendor/etc/init/android.hardware.security.keymint-service.beanpod.rc`
- `vendor/etc/init/hw/meta_init.vendor.rc:11` — `import /vendor/etc/init/hw/meta_init.rc`
- `vendor/etc/init/hw/multi_init.rc:3` — `import /system_ext/etc/init/aee_aed.rc`
- `vendor/etc/init/hw/multi_init.rc:4` — `import /system_ext/etc/init/aee_aed64.rc`
- `vendor/etc/init/hw/multi_init.rc:5` — `import /vendor/etc/init/aee_aedv.rc`
- `vendor/etc/init/hw/multi_init.rc:6` — `import /vendor/etc/init/aee_aedv64.rc`
- `vendor/etc/init/hw/multi_init.rc:7` — `import /system/etc/init/logd.rc`
- `vendor/etc/init/hw/multi_init.rc:8` — `import /system/etc/init/logd_e.rc`
- `vendor/etc/init/hw/multi_init.rc:9` — `import /system/etc/init/logcatd.rc`
- `vendor/etc/init/hw/multi_init.rc:10` — `import /system/etc/init/storagemanagerd.rc`
- `vendor/etc/init/hw/multi_init.rc:11` — `import /system/etc/init/mobile_log_d.rc`
- `vendor/etc/init/hw/multi_init.rc:12` — `import /system/etc/init/android.system.suspend@1.0-service.rc`
- `vendor/etc/init/hw/multi_init.rc:13` — `import /system/etc/init/wait_for_keymaster.rc`
- `vendor/etc/init/hw/multi_init.rc:14` — `import /system/etc/init/keystore2.rc`
- `vendor/etc/init/hw/multi_init.rc:15` — `import /vendor/etc/init/storageproxyd.rc`
- `vendor/etc/init/hw/multi_init.rc:16` — `import /vendor/etc/init/android.hardware.keymaster@3.0-service.rc`
- `vendor/etc/init/hw/multi_init.rc:17` — `import /vendor/etc/init/android.hardware.keymaster@3.0-service.trustonic.rc`
- `vendor/etc/init/hw/multi_init.rc:18` — `import /vendor/etc/init/android.hardware.keymaster@4.0-service.rc`
- `vendor/etc/init/hw/multi_init.rc:19` — `import /vendor/etc/init/android.hardware.keymaster@4.0-service.trustonic.rc`
- `vendor/etc/init/hw/multi_init.rc:20` — `import /vendor/etc/init/android.hardware.keymaster@4.0-service.beanpod.rc`
- `vendor/etc/init/hw/multi_init.rc:21` — `import /vendor/etc/init/android.hardware.keymaster@4.0-service.beanpod.lite.rc`
- `vendor/etc/init/hw/multi_init.rc:22` — `import /vendor/etc/init/android.hardware.keymaster@4.0-service.trustkernel.rc`
- `vendor/etc/init/hw/multi_init.rc:23` — `import /vendor/etc/init/android.hardware.keymaster@4.0-service.mtee.rc`
- `vendor/etc/init/hw/multi_init.rc:24` — `import /vendor/etc/init/android.hardware.keymaster@4.1-service.rc`
- `vendor/etc/init/hw/multi_init.rc:25` — `import /vendor/etc/init/android.hardware.keymaster@4.1-service.trustonic.rc`
- `vendor/etc/init/hw/multi_init.rc:26` — `import /vendor/etc/init/android.hardware.keymaster@4.1-service.beanpod.rc`
- `vendor/etc/init/hw/multi_init.rc:27` — `import /vendor/etc/init/android.hardware.keymaster@4.1-service.beanpod.lite.rc`
- `vendor/etc/init/hw/multi_init.rc:28` — `import /vendor/etc/init/android.hardware.keymaster@4.1-service.trustkernel.rc`
- `vendor/etc/init/hw/multi_init.rc:29` — `import /vendor/etc/init/android.hardware.keymaster@4.1-service.mtee.rc`
- `vendor/etc/init/hw/multi_init.rc:30` — `import /vendor/etc/init/android.hardware.security.keymint-service.rc`
- `vendor/etc/init/hw/multi_init.rc:31` — `import /vendor/etc/init/android.hardware.security.keymint-service.trustonic.rc`
- `vendor/etc/init/hw/multi_init.rc:32` — `import /vendor/etc/init/android.hardware.security.keymint-service.beanpod.rc`
- `vendor/etc/init/hw/multi_init.rc:34` — `import /vendor/etc/init/vendor.mediatek.hardware.keymanage@1.0-service.rc`
- `vendor/etc/init/hw/multi_init.rc:35` — `import /vendor/etc/init/android.hardware.audio.service.mediatek.rc`
- `vendor/etc/init/hw/multi_init.rc:36` — `import /vendor/etc/init/vendor.mediatek.hardware.keymaster_attestation@1.1-service.rc`
- `vendor/etc/init/hw/multi_init.rc:37` — `import /vendor/etc/init/android.hardware.nfc@1.2-service-st.rc`
- `vendor/etc/init/hw/multi_init.rc:38` — `import /vendor/etc/init/tee.rc`
- `vendor/etc/init/hw/multi_init.rc:39` — `import /vendor/etc/init/vendor.mediatek.hardware.nvram@1.1-sevice.rc`
- `vendor/etc/init/hw/multi_init.rc:40` — `import /vendor/etc/init/vendor.mediatek.hardware.nvram@1.1-sevice-lazy.rc`
- `vendor/etc/init/hw/multi_init.rc:41` — `import /vendor/etc/init/android.hardware.light@2.0-service-mediatek.rc`
- `vendor/etc/init/hw/multi_init.rc:42` — `import /vendor/etc/init/android.hardware.light@2.0-service-mediatek-lazy.rc`
- `vendor/etc/init/hw/multi_init.rc:43` — `import /vendor/etc/init/lights-mtk-default.rc`
- `vendor/etc/init/hw/multi_init.rc:44` — `import /vendor/etc/init/lights-mtk-lazy.rc`
- `vendor/etc/init/hw/multi_init.rc:45` — `import /vendor/etc/init/merged_hal_service.rc`
- `vendor/etc/init/hw/multi_init.rc:46` — `import /vendor/etc/init/spm_script.rc`
- `vendor/etc/init/hw/multi_init.rc:47` — `import /vendor/etc/init/nvram_daemon.rc`
- `vendor/etc/init/hw/multi_init.rc:48` — `import /vendor/etc/init/microtrust.bp_kmsetkey_ca.rc`
- `vendor/etc/init/hw/multi_init.rc:49` — `import /vendor/etc/init/vendor.microtrust.hardware.thh@2.0-service.rc`
- `vendor/etc/init/hw/multi_init.rc:50` — `import /vendor/etc/init/microtrust.init_thh.rc`
- `vendor/etc/init/hw/factory_init.rc:357` — `mount_all --early`
- `vendor/etc/init/hw/factory_init.rc:449` — `mount_all --late`
- `vendor/etc/init/hw/factory_init.rc:693` — `start mount_all_storages`
- `vendor/etc/init/hw/init.mt6895.rc:169` — `mount_all --early`
- `vendor/etc/init/hw/init.mt6895.rc:197` — `mount_all --late`
- `vendor/etc/init/hw/meta_init.rc:152` — `mount_all --early`
- `vendor/etc/init/hw/meta_init.rc:215` — `mount_all --late`
- `vendor/etc/init/hw/meta_init.rc:353` — `start mount_all_storages`

## Module, hardware, and service references

- `vendor/etc/init/hw/factory_init.connectivity.common.rc:63` — `insmod /vendor/lib/modules/connfem.ko`
- `vendor/etc/init/hw/factory_init.connectivity.common.rc:67` — `insmod /vendor/lib/modules/bt_drv_${ro.vendor.bt.platform}.ko`
- `vendor/etc/init/hw/factory_init.connectivity.common.rc:71` — `insmod /vendor/lib/modules/${ro.vendor.wlan.chrdev}.ko`
- `vendor/etc/init/hw/factory_init.connectivity.common.rc:72` — `insmod /vendor/lib/modules/wlan_drv_${ro.vendor.wlan.gen}.ko`
- `vendor/etc/init/hw/factory_init.connectivity.common.rc:77` — `insmod /vendor/lib/modules/fmradio_drv_${ro.vendor.fm.platform}.ko`
- `vendor/etc/init/hw/factory_init.connectivity.common.rc:81` — `insmod /vendor/lib/modules/${ro.vendor.gps.chrdev}.ko`
- `vendor/etc/init/hw/factory_init.connectivity.rc:26` — `insmod /vendor/lib/modules/conninfra.ko`
- `vendor/etc/init/hw/init.mt6895.rc:1183` — `insmod /vendor/lib/modules/fpsgo.ko`
- `vendor/etc/init/hw/init.mt6895.rc:1187` — `insmod /vendor/lib/modules/msync2_dms.ko`
- `vendor/etc/init/hw/init.mt6895.rc:1189` — `insmod /vendor/lib/modules/msync2_frd.ko`
- `vendor/etc/init/hw/meta_init.connectivity.common.rc:57` — `insmod /vendor/lib/modules/connfem.ko`
- `vendor/etc/init/hw/meta_init.connectivity.common.rc:61` — `insmod /vendor/lib/modules/bt_drv_${ro.vendor.bt.platform}.ko`
- `vendor/etc/init/hw/meta_init.connectivity.common.rc:65` — `insmod /vendor/lib/modules/${ro.vendor.wlan.chrdev}.ko`
- `vendor/etc/init/hw/meta_init.connectivity.common.rc:66` — `insmod /vendor/lib/modules/wlan_drv_${ro.vendor.wlan.gen}.ko`
- `vendor/etc/init/hw/meta_init.connectivity.common.rc:70` — `insmod /vendor/lib/modules/fmradio_drv_${ro.vendor.fm.platform}.ko`
- `vendor/etc/init/hw/meta_init.connectivity.common.rc:74` — `insmod /vendor/lib/modules/${ro.vendor.gps.chrdev}.ko`
- `vendor/etc/init/hw/meta_init.connectivity.rc:28` — `insmod /vendor/lib/modules/conninfra.ko`
- `vendor/etc/init/init.bt_drv.rc:3` — `insmod /vendor/lib/modules/bt_drv_${ro.vendor.bt.platform}.ko`
- `vendor/etc/init/init.bt_drv.rc:7` — `insmod /vendor/lib/modules/bt_drv_${ro.vendor.bt.platform}.ko`
- `vendor/etc/init/init.connfem.rc:2` — `insmod /vendor/lib/modules/connfem.ko`
- `vendor/etc/init/init.conninfra.rc:2` — `insmod /vendor/lib/modules/conninfra.ko`
- `vendor/etc/init/init.explorer_mtk.rc:2` — `insmod /vendor/lib/modules/explorer.ko`
- `vendor/etc/init/init.fmradio_drv.rc:4` — `insmod /vendor/lib/modules/fmradio_drv_${ro.vendor.fm.platform}.ko`
- `vendor/etc/init/init.gps_drv.rc:4` — `insmod /vendor/lib/modules/${ro.vendor.gps.chrdev}.ko`
- `vendor/etc/init/init.gps_pwr.rc:4` — `insmod /vendor/lib/modules/gps_pwr.ko`
- `vendor/etc/init/init.gps_scp.rc:4` — `insmod /vendor/lib/modules/gps_scp.ko`
- `vendor/etc/init/init.wlan_drv.rc:4` — `insmod /vendor/lib/modules/${ro.vendor.wlan.chrdev}.ko`
- `vendor/etc/init/init.wlan_drv.rc:5` — `insmod /vendor/lib/modules/wlan_drv_${ro.vendor.wlan.gen}.ko`

## SELinux and VINTF artifact hashes

- `vendor/etc/selinux/plat_pub_versioned.cil` — 951299 bytes — SHA-256 `66cd1d867b06636daffcb189a633a49b41e9750294327f76212f8cbe12f4bfd6`
- `vendor/etc/selinux/plat_pub_versioned_debug.cil` — 987724 bytes — SHA-256 `47e508b916f37ce9f590e9e159d598eace40522b86aa6c77f768dd9ce8ffa473`
- `vendor/etc/selinux/plat_sepolicy_vers.txt` — 5 bytes — SHA-256 `c1be93ff1e96d84c1d4f3cffbaa3654adfe996bb2c8263733d4f6aabed72b37f`
- `vendor/etc/selinux/selinux_denial_metadata` — 1503 bytes — SHA-256 `d34dc2f3db8497a3064b0ab204c68516d4c51326b7fdbd3819d7b53fe307e63f`
- `vendor/etc/selinux/vendor_file_contexts` — 140442 bytes — SHA-256 `646dd4d84cc8d121cd8ab4d663aadbb5b51738bdb235b4639b54404faf4c0c0e`
- `vendor/etc/selinux/vendor_hwservice_contexts` — 11851 bytes — SHA-256 `d7985e8c672ce3876e5bb80c08036193815ffeb7b5d55a193b47535aa7a741b0`
- `vendor/etc/selinux/vendor_mac_permissions.xml` — 2171 bytes — SHA-256 `2468ca3d207e1305335ded7fde38bfd65935db7f30fef2127c7d229d0db7273b`
- `vendor/etc/selinux/vendor_property_contexts` — 53035 bytes — SHA-256 `cdc5774bd89a2e9cce88d646f2009dfad0342a6f489ed6c2b6aaefda5b01f466`
- `vendor/etc/selinux/vendor_seapp_contexts` — 329 bytes — SHA-256 `6b4bed2ca53fffbb9e177789abc61071457496ab9e54fd7db867725cd9c4cfb6`
- `vendor/etc/selinux/vendor_sepolicy.cil` — 1577581 bytes — SHA-256 `4b00b9e7c46546a71030ff47666e8ff7d26b1ac673d57ce04bcd5c6c9903ab09`
- `vendor/etc/selinux/vendor_sepolicy_debug.cil` — 1572415 bytes — SHA-256 `b2ed49f3a4d0c7d1039b595f1fe8a17fab8294a697d7695e1baff8f07a425aa9`
- `vendor/etc/selinux/vendor_service_contexts` — 9802 bytes — SHA-256 `4e33f65ee327069df973a8498bcac941cb75010ca2d8c45701beaefd983cbcb9`
- `vendor/etc/selinux/vndservice_contexts` — 811 bytes — SHA-256 `8a4c9b1ad7a9d5ab0cca1bac9ed0636a585cd5e1aba9e8df81fb717fb2a39745`
- `odm/etc/selinux/precompiled_sepolicy` — 1535007 bytes — SHA-256 `39c45c5fa51a84db2bb6848492a99646714176019a38a958d99dc8dde8a2a9c8`
- `odm/etc/selinux/precompiled_sepolicy.plat_sepolicy_and_mapping.sha256` — 65 bytes — SHA-256 `b6b0e767a5f846847c0663d917dc9444da6d0b69780b8e8da286015e5fd78d0c`
- `odm/etc/selinux/precompiled_sepolicy.system_ext_sepolicy_and_mapping.sha256` — 65 bytes — SHA-256 `440de14f08189604917dd6a6da67e10d22af9bbf84fff309652360e7398950d6`
- `odm/etc/selinux/precompiled_sepolicy_debug` — 1561196 bytes — SHA-256 `6c46250283aa43b60eba55c7848ba6c6422cd4279d3a2b85e22e0e909a58b6b6`
- `odm/etc/selinux/precompiled_sepolicy_debug.plat_sepolicy_and_mapping.sha256` — 65 bytes — SHA-256 `281a46793ebac4722af1eec4919bb07a149ca8934fc384e4acb11f270b82b7aa`
- `odm/etc/selinux/precompiled_sepolicy_debug.product_sepolicy_and_mapping.sha256` — 65 bytes — SHA-256 `38acb15d02d5ac0f2a2789602e9df950c380d2799b4bdb59394e4eeabdd3a662`
- `odm/etc/selinux/precompiled_sepolicy_debug.system_ext_sepolicy_and_mapping.sha256` — 65 bytes — SHA-256 `c385295f11d7cc3aecec504740725e6774d60e4188465c9c160941ce62f1416b`
- `vendor/etc/vintf/compatibility_matrix.xml` — 1027 bytes — SHA-256 `7a147210c1ef43f4a0adeb58c7df2c97f15aeeb393e50916fc1a7c3625e4d7c5`
- `vendor/etc/vintf/manifest/android.hardware.boot@1.2.xml` — 221 bytes — SHA-256 `0c4d9c601e8ec42d712d3b55dc5e4806e915d7659325dcb1ea6f700c8d9c4d24`
- `vendor/etc/vintf/manifest/android.hardware.cas@1.2-service-lazy.xml` — 323 bytes — SHA-256 `9357fb5a7b17fe81638ec82f79d06007bb35c19016e676104fa55449b5f0f0d2`
- `vendor/etc/vintf/manifest/android.hardware.health@2.1.xml` — 218 bytes — SHA-256 `d79a8058bf0dd9d4cf7bf65f6ef2f47c3fd9452e641ebc746465d619aabb509c`
- `vendor/etc/vintf/manifest/android.hardware.neuralnetworks-shim-service-mtk.xml` — 327 bytes — SHA-256 `49df554834131e65bf3f78e12992b1977b082ed3874b762b925bc4108cee6e10`
- `vendor/etc/vintf/manifest/android.hardware.security.keymint-service.trustonic.xml` — 306 bytes — SHA-256 `a95ac8af61effb8641ed86ca09fd16fb8fd134c0e0563d3d9ddf9b0b6996f6f8`
- `vendor/etc/vintf/manifest/android.hardware.security.secureclock-service.trustonic.xml` — 173 bytes — SHA-256 `277e1e396afe9c77433d57725bbbd14fa61de401793b6d4a4d700378d3d6f2d4`
- `vendor/etc/vintf/manifest/android.hardware.security.sharedsecret-service.trustonic.xml` — 175 bytes — SHA-256 `cb999395fb9dfda0bcfd53798de5b89e0f93964ed79336cf2fcd6d6681a69b5d`
- `vendor/etc/vintf/manifest/android.hardware.usb@1.2-service-mediatekv2.xml` — 601 bytes — SHA-256 `be87fae12b41a166b2cc05ec85b8a7e18472a269d31d39ebcce7b72d0dc2d4d1`
- `vendor/etc/vintf/manifest/android.hardware.wifi.hostapd.xml` — 324 bytes — SHA-256 `1020895df3389441ee1044c3505a85331113b39027c4c951463379ff5da7279a`
- `vendor/etc/vintf/manifest/android.hardware.wifi.supplicant.xml` — 330 bytes — SHA-256 `5495ed30c5f5a99a306db5e4fa4a9ddf3180f22a691f0098590fc52d27c3b4be`
- `vendor/etc/vintf/manifest/android.hardware.wifi@1.0-service.xml` — 313 bytes — SHA-256 `35681b40ec1804b9ec4c30e46f5e775abf7c241710c4d350345f28065f2ada5e`
- `vendor/etc/vintf/manifest/gnss-default.xml` — 242 bytes — SHA-256 `d13e1e03d7a8fa64b57fd85b1792637ff6aede5e265f7d19b48c882eff58ac70`
- `vendor/etc/vintf/manifest/gnss@2.1-service.xml` — 344 bytes — SHA-256 `a12da17c3bfcba05f8a92c304a694e080244b34c1f88abb61d5351340493c505`
- `vendor/etc/vintf/manifest/lbs_hidl_service@1.0.xml` — 1336 bytes — SHA-256 `2baa23d0a533743467f3b890de6a3c7bff9dd48103b30dfd933f1a17a26601e2`
- `vendor/etc/vintf/manifest/lights-mtk-default.xml` — 171 bytes — SHA-256 `570ac710477a2e70c8c983e4eea18ddd398907af0502ac95557f4293e9f85cc9`
- `vendor/etc/vintf/manifest/manifest_android.hardware.drm@1.4-service.clearkey.xml` — 945 bytes — SHA-256 `0ef073491b14699e5317caa201856b7d2d51dcc6edf8da358e01356cd5e6b557`
- `vendor/etc/vintf/manifest/manifest_android.hardware.drm@1.4-service.widevine.xml` — 945 bytes — SHA-256 `2bf94c055e4f9049886b2a2675697b992ad75274074fb8c60f2a9d4b283f2cdb`
- `vendor/etc/vintf/manifest/manifest_apuware_apusys.xml` — 338 bytes — SHA-256 `f738a6e8eae85a3679a655d30c75a72fece5ab39e819e087681fb627e400a4a2`
- `vendor/etc/vintf/manifest/manifest_apuware_hmp.xml` — 333 bytes — SHA-256 `48caf48c2b253d2a329e7e028ede5db5655908a5f4f44dd46ab9de3c3530fb2c`
- `vendor/etc/vintf/manifest/manifest_apuware_utils.xml` — 337 bytes — SHA-256 `414049a172769e29667bfcf98f7277072854aaa3a34a070e995b867517707547`
- `vendor/etc/vintf/manifest/manifest_cameraprovider.xml` — 335 bytes — SHA-256 `a5cf93dc82f624085dec08b6aa3879000c5e9b5e233dd85888eae662bd5e7e3e`
- `vendor/etc/vintf/manifest/manifest_hwcomposer.xml` — 346 bytes — SHA-256 `292b48cd1cf3fa87149bf4b82ef9d14071488c2b896863c153fe9db19120432e`
- `vendor/etc/vintf/manifest/manifest_media_c2_V1_1_default.xml` — 313 bytes — SHA-256 `9872ad7bcb4f8aa1ee14470d63e0c3894e4edd01a1186419606d85a637053baf`
- `vendor/etc/vintf/manifest/manifest_oplus_cwb.xml` — 323 bytes — SHA-256 `2e332ba031718a261dc4b717c450715c82af3c870d39d5d978bcd95901342f69`
- `vendor/etc/vintf/manifest/manifest_soter_aidl.xml` — 622 bytes — SHA-256 `4145f425122a18f29fca400f031d66d7e0b8a84e4e67814f7a4c4adeb64ffb1c`
- `vendor/etc/vintf/manifest/memtrack-mediatek.xml` — 177 bytes — SHA-256 `fdeb03ea33d0b512156723e112761211d09e611b2d34243e320dd3b6a9e20ba6`
- `vendor/etc/vintf/manifest/power-default.xml` — 199 bytes — SHA-256 `d0dfa418a5735e9e6cc2652fb68c67442c71dae16e061390e35c35be4049f97e`
- `vendor/etc/vintf/manifest/vendor.mediatek.hardware.neuropilot.agent@1.0-service.xml` — 334 bytes — SHA-256 `81d517a075112fe8912904744506dd8657a72aaa9791c472bc1c9987dbc4b504`
- `vendor/etc/vintf/manifest/vendor.oplus.hardware.wifi.supplicant.xml` — 224 bytes — SHA-256 `7173dd169105d820ffcc179342f53fd3b3aaf1d971d1242b37c2a2a5e22ad36d`
- `vendor/etc/vintf/manifest.xml` — 17829 bytes — SHA-256 `0a3f861d6918fe9c8badeaf9da3c02b89d6763329603dc7d30668e666e37ca57`
- `odm/etc/vintf/manifest/android.hardware.power.stats-service.oplus.xml` — 191 bytes — SHA-256 `a7cb65b5c531eab270bf4c896e562fd5833b7ac0ce0e0fc68d7981b2a7c653c2`
- `odm/etc/vintf/manifest/android.hardware.power.stats.IPowerStats.xml` — 201 bytes — SHA-256 `211bf36b29741676d8d7f8640299bd7646ed9109ea0a126005ccf907d4da502e`
- `odm/etc/vintf/manifest/device_manifest_communication_center_aidl.xml` — 199 bytes — SHA-256 `f2dedef2a17558666039322aa2f0eb1778873c1fdff40322a41a0c8dfa846d2f`
- `odm/etc/vintf/manifest/device_manifest_subsys.xml` — 1747 bytes — SHA-256 `85edcd76e37478c2227705ec782f7f537fc28c72f680d492ab00184572b2df83`
- `odm/etc/vintf/manifest/manifest_engineer_aidl.xml` — 284 bytes — SHA-256 `d711eb02c28c4c721266f69701dfe8bf4f33d1d5e13cd8d55ed98cd198eda150`
- `odm/etc/vintf/manifest/manifest_misc_aidl.xml` — 821 bytes — SHA-256 `2863c4ff0605bce2ef03571554fece7ac81bdb55a5e23347fe6d215cc6d89ec6`
- `odm/etc/vintf/manifest/manifest_nfc_sn100t.xml` — 1051 bytes — SHA-256 `d2a71f29a417333eff697d126bfb003761e9bf50b9bc40d473ea06e1cc9d7474`
- `odm/etc/vintf/manifest/manifest_oplusSensor_aidl.xml` — 609 bytes — SHA-256 `d636e97084fac450b2b537ac3d4b803b9746a06b31bd8db2cd5fe65308397fbb`
- `odm/etc/vintf/manifest/manifest_oplus_bluetooth_audio_extend.xml` — 362 bytes — SHA-256 `3baaab6a9498fc9c5c26850ce77594cebb3b6bcea885baa5388bfbdfb03f1f7c`
- `odm/etc/vintf/manifest/manifest_oplus_cameraextension_aidl.xml` — 280 bytes — SHA-256 `4205c8027ef888ed8f1e67808b12099eac05c771a53790840c50188d4bc903de`
- `odm/etc/vintf/manifest/manifest_oplus_cammidasservice_aidl.xml` — 576 bytes — SHA-256 `bb1a634e58ff99fb8820de772099bc6de882faa4f1dbd4b6d21df76d2022a390`
- `odm/etc/vintf/manifest/manifest_oplus_charger_aidl.xml` — 247 bytes — SHA-256 `aa7d0d744596a998ae9a3c53426909a9f0c5b6a5bfe049f254191b06c4e57a15`
- `odm/etc/vintf/manifest/manifest_oplus_cryptoeng.xml` — 1000 bytes — SHA-256 `876d38b5e7c787945223fca17cf8d6ab912e863d927c796ccabb56f0f4ba7936`
- `odm/etc/vintf/manifest/manifest_oplus_displaypanelfeature.xml` — 757 bytes — SHA-256 `41a80bac8d791b9e282f465a9af3bd95440df4b522fd6058644391fd0ba1a384`
- `odm/etc/vintf/manifest/manifest_oplus_face.xml` — 179 bytes — SHA-256 `27d15c5e7699b2b18607ce6b5327a5caf916535036cee0764bc02d6a42ac576e`
- `odm/etc/vintf/manifest/manifest_oplus_felica.xml` — 370 bytes — SHA-256 `697c4a0892ae044a2e41179c79fd9101245c2b8b8eef2fe4c25a3c72deac7b47`
- `odm/etc/vintf/manifest/manifest_oplus_fido.xml` — 711 bytes — SHA-256 `30069809305151b3c6ccb574a58d5dc0bf3966d431c296835c7d28392bf81c4a`
- `odm/etc/vintf/manifest/manifest_oplus_fingerprint.xml` — 1116 bytes — SHA-256 `9980b3029141e91eccd4a03b3dd3db513e1aa373dc1578354dbdc88f00ce87d1`
- `odm/etc/vintf/manifest/manifest_oplus_gameopt.xml` — 656 bytes — SHA-256 `31bc35ab5f62eb6d7b7990fea78b962ae37a1cec1a09e9395f79c2d8eaa3e605`
- `odm/etc/vintf/manifest/manifest_oplus_ifaa.xml` — 729 bytes — SHA-256 `fd95bdbd73c8ca63a2ad49d9f455142946550729487fe1f491302674d7f2ff00`
- `odm/etc/vintf/manifest/manifest_oplus_lmvibrator.xml` — 765 bytes — SHA-256 `132e66cc7efe16fe2c278abb70c78262178bff9ce6686e31c9a2f2734c2b7fb3`
- `odm/etc/vintf/manifest/manifest_oplus_nfcExtns.xml` — 323 bytes — SHA-256 `616d4747f9f8bdeadcc80df2eaabcf656518e4c10b2c4f84b70b2639c15d80a7`
- `odm/etc/vintf/manifest/manifest_oplus_nfc_aidl.xml` — 358 bytes — SHA-256 `29cb7951a231e6518a09a4dd815a85ce54d3833dd013281ef02e3aa949a6f434`
- `odm/etc/vintf/manifest/manifest_oplus_sendextcamcmd.xml` — 635 bytes — SHA-256 `a5574064d2473b9a5043f6fa3305b28b781f89dbd07505a5af65c694baa30ab9`
- `odm/etc/vintf/manifest/manifest_oplus_stability_project_aidl.xml` — 229 bytes — SHA-256 `c4149e857061e3094bd9b2947b83d8b016181095bebfd04ffebd57ba64fe810e`
- `odm/etc/vintf/manifest/manifest_oplus_virtualdevice_audio.xml` — 344 bytes — SHA-256 `aa3b8ec7626cfe2f85fb2a46883c6518f7080a1a075d18228ed9b5aa3feefba3`
- `odm/etc/vintf/manifest/manifest_oplus_virtualdevice_camera.xml` — 703 bytes — SHA-256 `c4bf1283bfcd163fc919217ae2148e772a2a7643dc9f909b34c4177879e82e15`
- `odm/etc/vintf/manifest/manifest_performance_aidl.xml` — 255 bytes — SHA-256 `191e8d0ea41a9234f2b2513fb4a15e86d2e1fce3e64bc5b502589be7486d9ec2`
- `odm/etc/vintf/manifest/manifest_powermonitor_aidl.xml` — 263 bytes — SHA-256 `80ffc78074bca14418a9b776a4a9850f1367d759566ccf25867b95d09d210f68`
- `odm/etc/vintf/manifest/manifest_rpmh_aidl.xml` — 173 bytes — SHA-256 `f86128f8c22361f249b91b7fe1660707034934b9fab31ae43525211e29c1726c`
- `odm/etc/vintf/manifest/manifest_secure_element.xml` — 1824 bytes — SHA-256 `ef6e48a0c25ef4e237dc1d7b4df2e8fdad601f95db84d74e1d25d78b86d24490`
- `odm/etc/vintf/manifest/manifest_touch_aidl.xml` — 248 bytes — SHA-256 `126b45cba5cbbb0a247025dfa270dc0d4591b836f49fb0666407943d84eb3a5e`
- `odm/etc/vintf/manifest/manifest_transmessage.xml` — 332 bytes — SHA-256 `a003c9dd02b8d202c7b04862e976be2bbebe0d9665825a140da44c700df0c6b5`
- `odm/etc/vintf/manifest/oplus_aidl_wifi_service_device_manifest.xml` — 214 bytes — SHA-256 `986f674534f0705a755d0e84048dcad71430428842587311ca0aa838b9b9ee70`
- `odm/etc/vintf/manifest/ormsHalService-default.xml` — 228 bytes — SHA-256 `51672e9c55e39b7aa316129ba080e706c41cb2a64670f69169227437cbe87d5f`
- `odm/etc/vintf/manifest/vendor.oplus.hardware.hdcp.service.xml` — 276 bytes — SHA-256 `bc23bf78adb13359b4ae589bfd88b54281bacf796950e15df11acdf2481f5fe6`
- `odm/etc/vintf/manifest/vendor.oplus.hardware.olc2_aidl.xml` — 210 bytes — SHA-256 `ced76d3fa75a1ac50b8192ae64116c8a27262adc6b8415515f1e6437edb18443`
- `odm/etc/vintf/manifest/vendor.oplus.hardware.urcc-service.xml` — 265 bytes — SHA-256 `48f86f217c856b9bba50c1267a37622f5f6a9bf04300e15dd58a42163e399ce6`
- `odm/etc/vintf/manifest/vendor.pixelworks.hardware.display.iris-service.xml` — 355 bytes — SHA-256 `94c6c3f0366f60eda3fa2218f4937adbb9e07947099333a1390ba28900380615`
- `odm/etc/vintf/manifest/vendor.pixelworks.hardware.feature.irisfeature-service.xml` — 367 bytes — SHA-256 `a873de02c4625ec9133cad94679518836961fe0e3247071be165c03f7a4067f7`
- `odm/etc/vintf/manifest/vibrator-default.xml` — 205 bytes — SHA-256 `a23edac889657691063ae2fe22b0408f64b79175ab0ca5fd766b17da94658a7c`
- `odm/etc/vintf/manifest_dsds.xml` — 3673 bytes — SHA-256 `b2914d0a6a4ef6e6ff9885129768f406594be58088380620fe7fca5fa8bc1584`
- `odm/etc/vintf/manifest_ss.xml` — 2758 bytes — SHA-256 `d2d938baa12ae06737e460c0d6a4a3366d6f24e05d6152d7cfc6de923482fe58`

## Dependency interpretation

- Android init rc files require Android init/property/mount/SELinux semantics; they are not directly executable by a standalone Linux PID 1.
- A service definition is evidence of a stock Android dependency, not proof that the service is mandatory for a minimal native boot.
- SELinux policy and context files are Android policy inputs and cannot be treated as a ready-to-load standalone Linux policy.
- Hardware access must be reimplemented behind explicit Linux services; raw /sys writes and module insertion are not copied into AURA init.
- Files in vendor_boot/vendor_dlkm are outside these extracted partitions; use the separately hashed module ABI/load-order evidence for those artifacts.

## Limits

- Static source/configuration inspection only; no Android init execution was traced.
- Some file contexts and binary policy contents are hashed but not decompiled here.
- No native driver probe, thermal measurement, USB gadget bind, or SELinux transition was performed.

## References extracted from init scripts

### Modules

- `/vendor/lib/modules/connfem.ko`
- `/vendor/lib/modules/conninfra.ko`
- `/vendor/lib/modules/explorer.ko`
- `/vendor/lib/modules/fpsgo.ko`
- `/vendor/lib/modules/gps_pwr.ko`
- `/vendor/lib/modules/gps_scp.ko`
- `/vendor/lib/modules/msync2_dms.ko`
- `/vendor/lib/modules/msync2_frd.ko`

### Vendor Binaries

- `/vendor/bin/aee_aedv64_v2`
- `/vendor/bin/aeev_v2`
- `/vendor/bin/atci_service`
- `/vendor/bin/atcid`
- `/vendor/bin/audiocmdservice_atci`
- `/vendor/bin/bip_ap`
- `/vendor/bin/boringssl_self_test32`
- `/vendor/bin/boringssl_self_test64`
- `/vendor/bin/bt_dump`
- `/vendor/bin/ccci_mdinit`
- `/vendor/bin/ccci_rpcd`
- `/vendor/bin/conninfra_loader`
- `/vendor/bin/dmc_core`
- `/vendor/bin/dramagingftm`
- `/vendor/bin/eara_io_service`
- `/vendor/bin/em_hidl`
- `/vendor/bin/factory`
- `/vendor/bin/flashagingftm`
- `/vendor/bin/fpsgo`
- `/vendor/bin/fuelgauged`
- `/vendor/bin/fuelgauged_nvram`
- `/vendor/bin/gbe`
- `/vendor/bin/gsm0710muxd`
- `/vendor/bin/hw/android.hardware.audio.service.mediatek`
- `/vendor/bin/hw/android.hardware.bluetooth`
- `/vendor/bin/hw/android.hardware.boot`
- `/vendor/bin/hw/android.hardware.cas`
- `/vendor/bin/hw/android.hardware.drm`
- `/vendor/bin/hw/android.hardware.gatekeeper`
- `/vendor/bin/hw/android.hardware.gnss-service.mediatek`
- `/vendor/bin/hw/android.hardware.graphics.allocator`
- `/vendor/bin/hw/android.hardware.graphics.composer`
- `/vendor/bin/hw/android.hardware.health`
- `/vendor/bin/hw/android.hardware.lights-service.mediatek`
- `/vendor/bin/hw/android.hardware.media.c2`
- `/vendor/bin/hw/android.hardware.media.omx`
- `/vendor/bin/hw/android.hardware.memtrack-service.mediatek`
- `/vendor/bin/hw/android.hardware.neuralnetworks-shim-service-mtk`
- `/vendor/bin/hw/android.hardware.secure_element`
- `/vendor/bin/hw/android.hardware.security.keymint-service.trustonic`
- `/vendor/bin/hw/android.hardware.sensors`
- `/vendor/bin/hw/android.hardware.thermal`
- `/vendor/bin/hw/android.hardware.usb`
- `/vendor/bin/hw/android.hardware.wifi`
- `/vendor/bin/hw/camerahalserver`
- `/vendor/bin/hw/hostapd`
- `/vendor/bin/hw/mtkfusionrild`
- `/vendor/bin/hw/tetheroffloadservice`
- `/vendor/bin/hw/vendor.mediatek.hardware.aee`
- `/vendor/bin/hw/vendor.mediatek.hardware.keymaster_attestation`
- `/vendor/bin/hw/vendor.mediatek.hardware.mmagent`
- `/vendor/bin/hw/vendor.mediatek.hardware.mms`
- `/vendor/bin/hw/vendor.mediatek.hardware.mtkpower`
- `/vendor/bin/hw/vendor.mediatek.hardware.nvram`
- `/vendor/bin/hw/vendor.mediatek.hardware.nwk_opt`
- `/vendor/bin/hw/vendor.mediatek.hardware.pq`
- `/vendor/bin/hw/vendor.trustonic.soter`
- `/vendor/bin/hw/vtservice_hidl`
- `/vendor/bin/hw/wpa_supplicant`
- `/vendor/bin/init.insmod.sh`
- `/vendor/bin/init.oplus.bsp_cpu_dvfs.sh`
- `/vendor/bin/init.oplus.bsp_ddr_vcorefs.sh`
- `/vendor/bin/install-recovery.sh`
- `/vendor/bin/ioscheduler_switch.sh`
- `/vendor/bin/ipsec_mon`
- `/vendor/bin/lbs_hidl_service`
- `/vendor/bin/loghidlvendorservice`
- `/vendor/bin/mcDriverDaemon`
- `/vendor/bin/md_monitor`
- `/vendor/bin/meta_tst`
- `/vendor/bin/mnld`
- `/vendor/bin/mtk_agpsd`
- `/vendor/bin/mtk_pkm_service`
- `/vendor/bin/muxreport`
- `/vendor/bin/netdagent`
- `/vendor/bin/nvram_daemon`
- `/vendor/bin/permission_check`
- `/vendor/bin/sbltestreportftm`
- `/vendor/bin/sh`
- `/vendor/bin/smartcharging`
- `/vendor/bin/spm_loader`
- `/vendor/bin/swap_enable.sh`
- `/vendor/bin/thermal_core`
- `/vendor/bin/thermal_manager`
- `/vendor/bin/v3avpud`
- `/vendor/bin/vndservicemanager`
- `/vendor/bin/volte_clientapi_ua`
- `/vendor/bin/wifi_dump`
- `/vendor/bin/wlan_assistant`

### Sysfs

- `/sys/block/dm-0/queue/read_ahead_kb`
- `/sys/block/dm-1/queue/read_ahead_kb`
- `/sys/block/dm-2/queue/read_ahead_kb`
- `/sys/block/dm-3/queue/read_ahead_kb`
- `/sys/block/dm-4/queue/read_ahead_kb`
- `/sys/block/dm-5/queue/read_ahead_kb`
- `/sys/block/mmcblk0/queue/iostats`
- `/sys/block/mmcblk0/queue/nr_requests`
- `/sys/block/mmcblk0/queue/read_ahead_kb`
- `/sys/block/sdc/queue/iostats`
- `/sys/block/sdc/queue/nr_requests`
- `/sys/block/sdc/queue/read_ahead_kb`
- `/sys/block/zram0/comp_algorithm`
- `/sys/bus/platform/devices/battery/FG_daemon_log_level`
- `/sys/class/android_usb/android0/f_mass_storage/bicr`
- `/sys/class/android_usb/android0/f_mass_storage/lun/file`
- `/sys/class/android_usb/android0/f_mtp/cpu_mask`
- `/sys/class/android_usb/android0/iSerial`
- `/sys/class/devfreq/mtk-dvfsrc-devfreq/userspace/set_freq`
- `/sys/class/leds/vibrator/trigger`
- `/sys/class/misc/mali0/device/pm_poweroff`
- `/sys/class/misc/mali0/device/power_policy`
- `/sys/class/misc/md32/md32_boot`
- `/sys/class/net/ccmni0/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni1/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni10/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni11/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni12/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni13/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni14/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni15/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni16/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni17/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni18/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni19/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni2/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni20/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni3/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni4/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni5/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni6/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni7/queues/rx-0/rps_cpus`
- `/sys/class/net/ccmni9/queues/rx-0/rps_cpus`
- `/sys/class/oplus_chg/battery/aging_ffc_data`
- `/sys/class/oplus_chg/battery/gauge_info`
- `/sys/class/oplus_chg/battery/normal_cool_down`
- `/sys/class/oplus_chg/battery/normal_current_now`
- `/sys/class/oplus_chg/battery/pkg_name`
- `/sys/class/oplus_chg/battery/slow_chg_en`
- `/sys/class/oplus_sensor/m_virtual_sensor_misc/virtual_sensoractive`
- `/sys/class/oplus_sensor/m_virtual_sensor_misc/virtual_sensorbatch`
- `/sys/class/oplus_sensor/m_virtual_sensor_misc/virtual_sensordelay`
- `/sys/class/oplus_sensor/m_virtual_sensor_misc/virtual_sensorflush`
- `/sys/class/power_supply/battery/current_now`
- `/sys/class/power_supply/battery/soc_ajust`
- `/sys/class/power_supply/battery/time_to_full_now`
- `/sys/class/typec/port0/data_role`
- `/sys/class/typec/port0/port_type`
- `/sys/class/typec/port0/power_role`
- `/sys/class/udc/`
- `/sys/class/udc/musb-hdrc/device/cmode`
- `/sys/class/usb_rawbulk/atc/enable`
- `/sys/class/usb_rawbulk/data/enable`
- `/sys/class/usb_rawbulk/ets/enable`
- `/sys/class/usb_rawbulk/gps/enable`
- `/sys/class/usb_rawbulk/pcv/enable`
- `/sys/devices/platform/battery/Charging_CallState`
- `/sys/devices/platform/battery_meter/FG_daemon_log_level`
- `/sys/devices/platform/charger/fast_chg_indicator`
- `/sys/devices/platform/gsensor/driver/cpsopmode`
- `/sys/devices/platform/gsensor/driver/cpsrange`
- `/sys/devices/platform/msensor/driver/cpsopmode`
- `/sys/devices/platform/msensor/driver/cpsreptxy`
- `/sys/devices/platform/msensor/driver/cpsreptz`
- `/sys/devices/platform/mt-pmic/low_battery_protect_stop`
- `/sys/devices/platform/mt-pmic/low_battery_protect_ut`
- `/sys/devices/platform/mt_usb/saving`
- `/sys/devices/platform/soc/11280000.i2c/i2c-5/5-0034/11280000.i2c`
- `/sys/devices/system/cpu/cpu4/cpufreq/scaling_max_freq`
- `/sys/devices/system/cpu/cpu7/cpufreq/scaling_max_freq`
- `/sys/devices/system/cpu/cpufreq/policy0/scaling_governor`
- `/sys/devices/system/cpu/cpufreq/policy0/scaling_min_freq`
- `/sys/devices/system/cpu/cpufreq/policy0/sugov_ext/target_loads`
- `/sys/devices/system/cpu/cpufreq/policy4/scaling_governor`
- `/sys/devices/system/cpu/cpufreq/policy4/scaling_min_freq`
- `/sys/devices/system/cpu/cpufreq/policy4/sugov_ext/target_loads`
- `/sys/devices/system/cpu/cpufreq/policy7/scaling_governor`
- `/sys/devices/system/cpu/cpufreq/policy7/scaling_min_freq`
- `/sys/devices/system/cpu/cpufreq/policy7/sugov_ext/target_loads`
- `/sys/devices/system/cpu/perf/enable`
- `/sys/kernel/debug`
- `/sys/kernel/debug/tracing/tracing_on`
- `/sys/kernel/eara_thermal/enable`
- `/sys/kernel/firmware_config/force_sysfs_fallback`
- `/sys/kernel/fpsgo/fstb/tfps_to_powerhal_enable`
- `/sys/kernel/mm/swap/vma_ra_enabled`
- `/sys/kernel/oplus_display/adfr_debug`
- `/sys/kernel/oplus_display/audio_ready`
- `/sys/kernel/oplus_display/ccd_check`
- `/sys/kernel/oplus_display/dim_alpha`
- `/sys/kernel/oplus_display/dim_dc_alpha`
- `/sys/kernel/oplus_display/dimlayer_set_bl`
- `/sys/kernel/oplus_display/dsi_cmd`
- `/sys/kernel/oplus_display/dynamic_osc_clock`
- `/sys/kernel/oplus_display/hbm`
- `/sys/kernel/oplus_display/notify_panel_blank`
- `/sys/kernel/oplus_display/oplus_brightness`
- `/sys/kernel/oplus_display/oplus_max_brightness`
- `/sys/kernel/oplus_display/panel_id`
- `/sys/kernel/oplus_display/panel_serial_number`
- `/sys/kernel/oplus_display/roundcorner`
- `/sys/kernel/oplus_display/vsync_switch`
- `/sys/kernel/printk`
- `/sys/kernel/rcu_expedited`
- `/sys/kernel/thermal/sports_mode`
- `/sys/kernel/tracing/buffer_size_kb`
- `/sys/kernel/tracing/events/android_fs/enable`
- `/sys/kernel/tracing/events/block/block_rq_complete/enable`
- `/sys/kernel/tracing/events/block/block_rq_insert/enable`
- `/sys/kernel/tracing/events/block/block_rq_issue/enable`
- `/sys/kernel/tracing/events/mtk_events/perf_index_l/enable`
- `/sys/kernel/tracing/events/mtk_events/perf_index_s/enable`
- `/sys/kernel/tracing/events/mtk_ftrace/enable`
- `/sys/kernel/tracing/events/perf_tracker/enable`
- `/sys/kernel/tracing/events/power/cpu_frequency/enable`
- `/sys/kernel/tracing/events/power/cpu_frequency_limits/enable`
- `/sys/kernel/tracing/events/sched/sched_blocked_reason/enable`
- `/sys/kernel/tracing/events/sched/sched_stat_iowait/enable`
- `/sys/kernel/tracing/events/sched/sched_switch/enable`
- `/sys/kernel/tracing/events/sched/sched_wakeup/enable`
- `/sys/kernel/tracing/events/sched/sched_wakeup_new/enable`
- `/sys/kernel/tracing/events/scheduler/sched_frequency_limits/enable`
- `/sys/kernel/tracing/events/sde/enable`
- `/sys/kernel/tracing/events/workqueue/workqueue_execute_end/enable`
- `/sys/kernel/tracing/events/workqueue/workqueue_execute_start/enable`
- `/sys/kernel/tracing/instances/bootreceiver/tracing_on`
- `/sys/kernel/tracing/instances/bsp/tracing_on`
- `/sys/kernel/tracing/instances/connsys/tracing_on`
- `/sys/kernel/tracing/instances/mmstat/buffer_size_kb`
- `/sys/kernel/tracing/instances/mmstat/events/mmstat/enable`
- `/sys/kernel/tracing/instances/mmstat/tracing_on`
- `/sys/kernel/tracing/instances/slog/tracing_on`
- `/sys/kernel/tracing/instances/wifi/tracing_on`
- `/sys/kernel/tracing/trace_marker`
- `/sys/kernel/tracing/trace_options`
- `/sys/kernel/tracing/tracing_on`
- `/sys/module/block/parameters/events_dfl_poll_msecs`
- `/sys/module/mtk_perf_ioctl_magt/parameters/thermal_aware_threshold`
- `/sys/module/musb_hdrc/parameters/mu3d_force_on`
- `/sys/module/tcp_cubic/parameters/hystart`
- `/sys/module/tcp_cubic/parameters/initial_ssthresh`
- `/sys/module/usb_f_mtp/parameters/mtp_rx_cont`
- `/sys/power/autosleep`
- `/sys/power/dcm_state`
- `/sys/power/pm_freeze_timeout`
- `/sys/power/pm_print_times`
- `/sys/power/sb_state`
- `/sys/power/state`
- `/sys/power/tuxonice`
- `/sys/power/tuxonice/do_hibernate`

## Exact `.640` EROFS and thermal-policy completion — 10 December 2026

Read-only `dump.erofs` inventory verified the retained `vendor`, `odm`, and `my_product` images against the partition manifest. Full entry inventory and hashes: `../logs/AURA_Phase28A1_ERofsInventory_20261210.json`; extended init/thermal/VINTF/SELinux snapshot and per-file hashes: `erofs_snapshot_20261210_v2/manifest.json`.

Exact `vendor/etc/init/hw/init.mt6895.rc` imports Android connectivity/USB/project/AEE/modem/sensor/cgroup rc files, invokes `mount_all --early` and `--late`, and runs `/system/bin/tune2fs` on `/dev/block/by-name/userdata` at line 170. AURA must not import or execute this sequence. The USB rc configures Android ConfigFS functions and UDC binding; these are Android property actions, not a standalone USB recipe. `init.thermal_core.rc` launches an Android daemon only under an Android property.

The exact thermal config is encoded; `thermal_core` requires Android runtime/MIPC/properties/HAL socket and accesses vendor-specific thermal sysfs. ODM's project-named temperature integers have no declared units/domain. The exact `.500` OnePlus kernel source includes LVTS/watchdog code but is not `.640`; source semantics remain provisional for the retained firmware. See `../03_Thermal_and_Power/AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md`.

No Android SELinux policy was reused. Physical boot remains **NO-GO** because the native policy, module load order under AURA, SELinux, watchdog/abort, and restore are not validated.


## Phase 28A.1.4 EROFS/init follow-up - 10 December 2026

The user-run full read-only inventory completed with fsck.erofs and targeted content indexing passing for vendor, odm and my_product. Snapshot: erofs_snapshot_resume_20261210T052610Z, 272 files / 34 directories; manifest SHA-256 da14b90b1bef031bd8b5d661b3d8466aa696a2d4b581f9b00417b97ce4dbd554. Full EROFS inventory JSON is ../logs/AURA_Phase28A1_ERofsInventory_20261210T052610Z.json (SHA-256 9bcf1216279c68fd6274e1d53726b2b88409e89031006cbc15dad8ed81010695); run log is ../logs/AURA_Phase28A1_ResumeEngineering_20261210T052610Z.txt.

The snapshot file hashes independently tie this result to exact .640 partition contents:

| Path relative to snapshot | SHA-256 | Native-Linux implication |
|---|---|---|
| vendor/etc/init/hw/init.mt6895.rc | 72db3252a664606c815e42bd4cc04ef2ba6b4335b0d3c0ebb358ffa9b3913263 | Android imports, property actions, mount_all, power/fuel-gauge actions and a tune2fs operation on userdata; do not reuse as AURA init. |
| vendor/etc/init/hw/init.mt6895.usb.rc | 65e3424b1f929acd24aaefd31d85a990d3b0fa74a48e8a7c0b735b9594b9625d | Creates Android ConfigFS functions and binds through Android properties; not a native gadget config. |
| vendor/etc/init/init.thermal_core.rc | d32b120f2f4b87909f9f18303a9c283361b0c70716fd3a156381d073ff110e7a | Starts /vendor/bin/thermal_core only on ro.vendor.mtk_thermal_2_0=1 and provides Android thermal_socket. |
| vendor/etc/init/init.wlan_drv.rc | a362c2c5c43a45808ec58d4a3570db71e246836a4ea945df5e624e2333355194 | Loads property-selected WLAN modules after vendor.connsys.driver.ready; module dependencies and KMI must match the selected kernel. |
| vendor/etc/init/init.bt_drv.rc | 05a7e1b3ddf0e8dcfb8af16dcf7e3906f6d63082903d22db755109078f7723df | Loads property-selected Bluetooth driver and adjusts Android debug-node ownership. |
| vendor/etc/init/init.gps_drv.rc | 4cfe0a8f1b30acaf6c1d9365dedd56755d23f1892e0bf0b702404b4ca42814ac | Loads property-selected GPS module after Android connectivity-ready state. |
| odm/etc/init/init.touchDaemon.rc | 7bb0131eba347c4b125d0f27b145965744485736a58b3ba0cc4bd22d470e7941 | Launches /odm/bin/touchDaemon, expects vendor device nodes and creates Android /data/vendor/touch paths. |
| vendor/etc/fstab.mt6895 | e01f5991ff895f34990fd8768605d71a0908f041278a3a64590e2a673643985c | Android fstab policy; do not apply unchanged to a native rootfs or mount Android userdata automatically. |

The RC semantics are tied to Android init, properties, HALs, SELinux domains, device nodes and partition layout. The extracted evidence maps required service/module dependencies but does not license running these scripts under a different init. AURA should start with only validated kernel-provided protection, use a narrowly authored native USB gadget config after controller/function testing, and add device services individually behind exact module/firmware/permission checks. Thermal policy stays disabled until the exact sensor/provider mapping and vendor policy semantics are proven.
