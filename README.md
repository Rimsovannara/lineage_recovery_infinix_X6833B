# LineageOS 20.0 Recovery Device Tree for Infinix Note 30 (`X6833B`) — Android 13

Standalone **LineageOS 20.0 (`lineage-20.0` / Android 13)** Recovery device tree for the **Infinix Note 30 (`X6833B`, MediaTek MT6789 / Helio G99)** targeting **Android 13 / XOS 13.0.0** (`230113V298` / `230113V299`, GKI `5.10.136`).

## Highlights
- Genuine **LineageOS 20.0 (Android 13)** Recovery (`LineageOS/android_bootable_recovery`, `lineage-20.0`) with touch UI, center notch margins (`108` px), ADB sideload, Virtual A/B `update_engine_sideload`, `fastbootd`, and MTK slot switching (`android.hardware.boot@1.2-mtkimpl`)
- Explicitly installs all **202 exact `230113V298` (`5.10.136`)** kernel modules, patched `transsion_touch_patched.ko`, 15 touch/haptic firmware files, `dtb.img` (`209,006` B), Virtual A/B `snapuserd`, and fixed `init.recovery.usb.rc` into `vendor_boot`
- Includes `manifest/generate_minimal_remove.py` to strip ~850+ ROM-only repositories during `repo sync` so LineageOS 20.0 Recovery builds cleanly inside GitHub Actions disk limits

## Building from Source

```bash
repo init --depth=1 -u https://github.com/LineageOS/android.git -b lineage-20.0 --git-lfs
git clone https://github.com/Rimsovannara/lineage_recovery_infinix_X6833B -b lineage-20.0 device/infinix/X6833B
python3 device/infinix/X6833B/manifest/generate_minimal_remove.py .repo/manifests .repo/local_manifests/remove-non-recovery.xml
repo sync -c -j4 --force-sync --no-clone-bundle --no-tags

source build/envsetup.sh
export ALLOW_MISSING_DEPENDENCIES=true
lunch lineage_X6833B-eng
mka -j$(nproc --all) adbd vendorbootimage
```

Automated builds run in `.github/workflows/Build LineageOS Recovery.yml`.
