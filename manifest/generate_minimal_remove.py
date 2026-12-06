#!/usr/bin/env python3
"""Generate a minimal remove-non-recovery.xml local manifest for LineageOS 20.0 recovery-only builds.

Strips ~850+ ROM-only projects (apps, frameworks/base, CTS, emulators, large prebuilts)
while retaining all repos required to build LineageOS 20.0 Recovery (vendorbootimage)
comfortably within GitHub Actions disk limits.
"""

import os
import sys
import xml.etree.ElementTree as ET


KEEP_EXACT = {
    "art",
    "bionic",
    "bootable/recovery",
    "bootable/libbootloader",
    "dalvik",
    "development",
    "device/common",
    "device/lineage/sepolicy",
    "frameworks/av",
    "frameworks/base",
    "frameworks/hardware/interfaces",
    "frameworks/libs/modules-utils",
    "frameworks/libs/net",
    "frameworks/native",
    "frameworks/opt/net/ims",
    "frameworks/opt/net/voip",
    "frameworks/opt/telephony",
    "frameworks/proto_logging",
    "hardware/interfaces",
    "hardware/libhardware",
    "hardware/libhardware_legacy",
    "hardware/lineage/compat",
    "hardware/lineage/interfaces",
    "kernel/configs",
    "libcore",
    "libnativehelper",
    "packages/providers/MediaProvider",
    "prebuilts/build-tools",
    "prebuilts/clang-tools",
    "prebuilts/clang/host/linux-x86",
    "prebuilts/gcc/linux-x86/aarch64/aarch64-linux-android-4.9",
    "prebuilts/gcc/linux-x86/arm/arm-linux-androideabi-4.9",
    "prebuilts/gcc/linux-x86/host/x86_64-linux-glibc2.17-4.8",
    "prebuilts/gcc/linux-x86/x86/x86_64-linux-android-4.9",
    "prebuilts/go/linux-x86",
    "prebuilts/misc",
    "prebuilts/python/linux-x86",
    "prebuilts/r8",
    "prebuilts/runtime",
    "prebuilts/rust",
    "prebuilts/sdk",
    "prebuilts/tools",
    "prebuilts/tools-lineage",
    "prebuilts/vndk/v31",
    "sdk",
    "test/app_compat/csuite",
    "test/vts",
    "test/vts-testcase/hal",
    "tools/apksig",
    "tools/metalava",
    "tools/platform-compat",
    "tools/repohooks",
    "tools/security",
    "vendor/lineage",
}

KEEP_PREFIXES = (
    "build/",
    "packages/modules/",
    "prebuilts/jdk/",
    "prebuilts/module_sdk/",
    "system/",
)

# Large non-recovery external/ repos safe to skip
DROP_EXTERNAL_PREFIXES = (
    "external/angle",
    "external/autotest",
    "external/caliper",
    "external/chromium",
    "external/clang",
    "external/cldr",
    "external/crosvm",
    "external/deqp",
    "external/dEQP",
    "external/exoplayer",
    "external/google-fonts",
    "external/jetbrains",
    "external/kotlinc",
    "external/ktfmt",
    "external/llvm",
    "external/mesa3d",
    "external/noto-fonts",
    "external/openscreen",
    "external/pdfium",
    "external/robolectric",
    "external/skia",
    "external/swiftshader",
    "external/tensorflow",
    "external/v8",
    "external/virglrenderer",
    "external/vulkan-validation-layers",
    "external/webrtc",
    "external/wmediumd",
)


def should_keep(path: str) -> bool:
    if "darwin" in path:
        return False
    if path in KEEP_EXACT:
        return True
    if path.startswith(KEEP_PREFIXES):
        return True
    if path.startswith("external/"):
        if any(path.startswith(d) for d in DROP_EXTERNAL_PREFIXES):
            return False
        return True
    return False


def collect_projects(manifests_dir: str):
    projs = {}  # path -> name
    files = [os.path.join(manifests_dir, "default.xml")]
    snip_dir = os.path.join(manifests_dir, "snippets")
    if os.path.isdir(snip_dir):
        for fn in sorted(os.listdir(snip_dir)):
            if fn.endswith(".xml"):
                files.append(os.path.join(snip_dir, fn))

    for fp in files:
        if not os.path.exists(fp):
            continue
        root = ET.parse(fp).getroot()
        for e in root.findall("remove-project"):
            n = e.attrib.get("name")
            p = e.attrib.get("path")
            projs = {k: v for k, v in projs.items() if v != n and k != p}
        for e in root.findall("project"):
            n = e.attrib["name"]
            p = e.attrib.get("path", n)
            projs[p] = n
    return projs


def main():
    if len(sys.argv) != 3:
        sys.exit(f"Usage: {sys.argv[0]} <manifests_dir> <out_remove_xml>")
    manifests_dir, out_xml = sys.argv[1], sys.argv[2]
    projs = collect_projects(manifests_dir)

    kept = []
    removed = []
    for p, n in sorted(projs.items()):
        if should_keep(p):
            kept.append((p, n))
        else:
            removed.append((p, n))

    os.makedirs(os.path.dirname(os.path.abspath(out_xml)), exist_ok=True)
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', "<manifest>"]
    seen = set()
    for p, n in removed:
        if n in seen:
            continue
        seen.add(n)
        lines.append(f'  <remove-project name="{n}" />')
    lines.append("</manifest>\n")
    with open(out_xml, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Minimal LineageOS 20.0 recovery manifest: keeping {len(kept)} projects, removing {len(seen)} projects.")


if __name__ == "__main__":
    main()
