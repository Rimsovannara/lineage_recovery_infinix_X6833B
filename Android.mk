#
# Copyright (C) 2023 The Android Open Source Project
# Copyright (C) 2023-2026 The OrangeFox Recovery Project
#
# SPDX-License-Identifier: Apache-2.0
#

LOCAL_PATH := $(call my-dir)

ifeq ($(TARGET_DEVICE),X6833B)
include $(call all-subdir-makefiles,$(LOCAL_PATH))
endif
