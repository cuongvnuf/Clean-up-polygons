# -*- coding: utf-8 -*-
"""
DLVT Cleaner Pro - QGIS Plugin
Công cụ làm sạch và chuẩn hóa dữ liệu không gian vùng trồng.
"""


def classFactory(iface):
    """Load DLVTCleanerPlugin class from file dlvt_cleaner_plugin."""
    from .dlvt_cleaner_plugin import DLVTCleanerPlugin
    return DLVTCleanerPlugin(iface)
