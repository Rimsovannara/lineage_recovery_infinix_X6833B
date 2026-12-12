# LineageOS 20.0 Recovery — Infinix Note 30

**Device:** `X6833B` · **Android:** 14 (`240703V808`)

Standalone LineageOS 20.0 Recovery (`lineage-20.0`) device tree for the **Infinix Note 30 (`X6833B`, MediaTek MT6789 / Helio G99)** targeting **Android 14 / XOS 14** (`X6833B-H894DEFGHI-U-GL-240703V808` / vendor `240703V680`, GKI `5.10.198` / `5.10.209` modules).

> **Hardware-Verified Live on Infinix Note 30 (`X6833B`)** — Boot, Novatek NT36672E touch (`fw_ver=0x22`), full `1080×2460` display & backlight (`2047/4095`), USB ADB, and Virtual A/B dynamic partitions all confirmed working.

<details>
<summary>On this page</summary>

- [Prebuilt Downloads](#prebuilt-downloads-github-releases)
- [Device Specifications](#device-specifications-240703v808--android-14)
- [What Works on Android 14](#what-works-on-android-14-240703v808)
- [Flashing Instructions](#flashing-instructions-unlocked-bootloader)
- [All Verified Infinix Note 30](#all-verified-infinix-note-30-x6833b-a14-recoveries--rom-ports)

</details>

## Prebuilt Downloads ([GitHub Releases](https://github.com/Rimsovannara/lineage_recovery_infinix_X6833B/releases))

### Android 14 / XOS 14 (`240703V808` — Latest, Recommended)

- **Release**: [`v2.0-A14-240703V808`](https://github.com/Rimsovannara/lineage_recovery_infinix_X6833B/releases/tag/v2.0-A14-240703V808) (CI Run `47616704289`)
- **Image**: [`vendor_boot.img`](https://github.com/Rimsovannara/lineage_recovery_infinix_X6833B/releases/download/v2.0-A14-240703V808/vendor_boot.img) (`64 MiB`, `LK_RAMDISK_SIZE`: `27.22 / 64.00 MiB`)
**SHA-256:**

```text
c61743896e1d26c9664b3b9f45d05f9a27daed562e7131269b010e9713f62b0c
```

> **Note:** LineageOS 20.0 Recovery targets Android 14 (`240703V808`) firmware only. For Android 13 (`230113V298`), use TWRP, OrangeFox, PBRP, or SHRP `v1.0-A13-230113V298`.

## Device Specifications (`240703V808` / Android 14)

- **Device / Model:** `Infinix-X6833B` / `Infinix X6833B` (`Infinix NOTE 30`)
- **SoC:** MediaTek MT6789 (Helio G99 — `2× A76 @ 2.2 GHz + 6× A55 @ 2.0 GHz`, Mali-G57 MC2)
- **Kernel / Modules:** GKI `5.10.198-android12-9` / `5.10.209-android12-9` stock A14 modules
- **Display & Touch:** `1080 × 2460` 120 Hz IPS LCD, Novatek `NT36672E` TDDI (`novatek_ts_fw*.bin`, `mtk-tpd`)
- **Recovery Partition:** Virtual A/B — Recovery inside `vendor_boot` (`64 MiB`, boot header v4)
- **Decryption / Features:** Verified live: ADB root (`ro.adb.secure=0`), Virtual A/B snapshot support, `adb sideload`, and `fastbootd`
- **Super Partition:** `10,175,676,416` B (`main` max `10,173,579,264` B; `erofs` + `ext4`)

## What Works on Android 14 (`240703V808`)

- **Clean Recovery & OS Boot**: Exact A14 `240703V808` / `240703V680` kernel modules, DTB, Virtual A/B `snapuserd`, and bootloader-compliant `LK_RAMDISK_SIZE` (`27.22 / 64.00 MiB`).
- **Novatek NT36672E Touchscreen Fixed**: Bundles all 5 `/vendor/firmware/novatek_ts_fw*.bin` firmware images + patched `transsion_touch.ko` (verified live: `nvt_update_firmware success`, `fw_ver=0x22`, `PID=0x6292`).
- **Storage, Decryption & Dynamic Partitions**: Verified live: ADB root (`ro.adb.secure=0`), Virtual A/B snapshot support, `adb sideload`, and `fastbootd`.
- **USB Connectivity & Haptics**: ADB, `adb sideload`, `fastbootd`, and AWINIC `aw8622x_haptic` vibration support.

## Flashing Instructions (Unlocked Bootloader)

```bash
adb reboot bootloader
fastboot flash vendor_boot vendor_boot.img
fastboot reboot recovery
```

> **Note for A/B devices:** Flash to your active slot (`fastboot flash vendor_boot vendor_boot.img` automatically targets the active slot, or specify `vendor_boot_a` / `vendor_boot_b`). Always keep a backup of your stock `vendor_boot` before flashing.

## All Verified Infinix Note 30 (`X6833B`) A14 Recoveries & ROM Ports

- **TWRP A14**: [recovery_device_infinix_X6833B](https://github.com/Rimsovannara/recovery_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808)
- **OrangeFox R12.0 A14**: [ofox_device_infinix_X6833B](https://github.com/Rimsovannara/ofox_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808)
- **PitchBlack Recovery (PBRP) A14**: [pbrp_device_infinix_X6833B](https://github.com/Rimsovannara/pbrp_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808)
- **SkyHawk Recovery (SHRP-Reborn) A14**: [shrp_device_infinix_X6833B](https://github.com/Rimsovannara/shrp_device_infinix_X6833B/releases/tag/v2.0-A14-240703V808)
- **LineageOS 20.0 Recovery A14**: [lineage_recovery_infinix_X6833B](https://github.com/Rimsovannara/lineage_recovery_infinix_X6833B/releases/tag/v2.0-A14-240703V808)
- **HyperOS 4 China (Android 17) Champion Port (`r8`)**: [GitHub Repo](https://github.com/Rimsovannara/hyperos4_port_infinix_X6833B) · [1-Click Single ZIP (SourceForge)](https://sourceforge.net/projects/hyperos4-infinix-x6833b/files/HyperOS4-OS4.0.4.0.XOJCNXM-X6833B-Experimental-Port-r8.zip/download)
