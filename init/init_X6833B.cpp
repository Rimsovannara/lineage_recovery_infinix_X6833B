/*
 * Copyright (C) 2023-2026 The OrangeFox Recovery Project
 *
 * SPDX-License-Identifier: Apache-2.0
 */

#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <android-base/properties.h>

#define _REALLY_INCLUDE_SYS__SYSTEM_PROPERTIES_H_
#include <sys/_system_properties.h>

using std::string;

namespace {

void property_override(const string& prop, const string& value) {
    auto pi = reinterpret_cast<prop_info*>(
        const_cast<prop_info*>(__system_property_find(prop.c_str())));

    if (pi != nullptr) {
        __system_property_update(pi, value.c_str(), value.size());
    } else {
        __system_property_add(prop.c_str(), prop.size(), value.c_str(), value.size());
    }
}

}  // namespace

void vendor_load_properties() {
    const string prop_partitions[] = {"", "system.", "vendor.", "odm.", "product.", "system_ext."};
    for (const string& part : prop_partitions) {
        property_override("ro.product." + part + "brand", "Infinix");
        property_override("ro.product." + part + "manufacturer", "INFINIX");
        property_override("ro.product." + part + "name", "X6833B-GL");
        property_override("ro.product." + part + "device", "Infinix-X6833B");
        property_override("ro.product." + part + "model", "Infinix X6833B");
        property_override("ro.product." + part + "marketname", "Infinix NOTE 30");
    }
}
