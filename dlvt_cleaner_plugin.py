# -*- coding: utf-8 -*-
"""
Main QGIS Plugin class for DLVT Cleaner Pro v3.0.
Đăng ký nút công cụ trên Toolbar, Menu Vector -> DLVT Cleaner Pro và Processing Toolbox Provider.
Tối ưu hóa cơ chế khởi động an toàn cùng QGIS (Lazy Import + Safe Processing Registration + Persistent QSettings).
Tác giả: Nguyen Trong Cuong - cuongnt@vnuf.edu.vn | Công cụ được tài trợ bởi tổ chức Forest Trends.
"""

import os
from qgis.PyQt.QtCore import QSettings
from qgis.PyQt.QtGui import QIcon
from qgis.PyQt.QtWidgets import QAction
from qgis.core import QgsApplication


class DLVTCleanerPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.plugin_dir = os.path.dirname(__file__)
        self.actions = []
        self.menu_name = "&Cleaner polygons for EUDR"
        self.provider = None
        self.dialog = None

    def initProcessing(self):
        """Đăng ký Processing Provider an toàn, tránh đăng ký trùng hoặc lỗi khi khởi động sớm."""
        if self.provider is not None:
            return
        try:
            reg = QgsApplication.processingRegistry()
            if reg is None:
                return
            if reg.providerById("dlvt_cleaner") is not None:
                return
            from .processing.provider import DLVTCleanerProvider
            self.provider = DLVTCleanerProvider()
            reg.addProvider(self.provider)
        except Exception:
            self.provider = None

    def initGui(self):
        """Khởi tạo giao diện Toolbar & Menu ngay khi QGIS mở lên."""
        icon_path = os.path.join(self.plugin_dir, "icon.svg")
        icon = QIcon(icon_path)
        parent_win = self.iface.mainWindow() if self.iface else None

        # Action 1: Main Dialog
        act_main = QAction(icon, "Cleaner polygons for EUDR — Làm sạch & Chuẩn hóa Vùng Trồng...", parent_win)
        act_main.setObjectName("cleanerPolygonsEudrMainAction")
        act_main.setStatusTip("Mở công cụ kiểm tra, lọc Duplicate, sửa Overlap và chuẩn hóa năm trồng phục vụ EUDR")
        act_main.triggered.connect(lambda checked=False: self.run(tab_index=0))
        self.iface.addToolBarIcon(act_main)
        self.iface.addPluginToVectorMenu(self.menu_name, act_main)
        self.actions.append(act_main)

        # Action 2: Direct shortcut to Help & Tool Info tab
        act_help = QAction(icon, "Hướng dẫn sử dụng & Thông tin công cụ (EUDR)", parent_win)
        act_help.setObjectName("cleanerPolygonsEudrHelpAction")
        act_help.setStatusTip("Xem tài liệu hướng dẫn chi tiết và quy trình chuẩn hóa dữ liệu vùng trồng EUDR")
        act_help.triggered.connect(lambda checked=False: self.run(tab_index=4))
        self.iface.addPluginToVectorMenu(self.menu_name, act_help)
        self.actions.append(act_help)

        # Đăng ký Processing Provider an toàn
        self.initProcessing()
        try:
            if hasattr(self.iface, "initializationCompleted"):
                self.iface.initializationCompleted.connect(self.initProcessing)
        except Exception:
            pass

        # Đảm bảo lưu cờ kích hoạt trong QSettings để tự khởi động cùng QGIS ở các lần mở tiếp theo
        try:
            s = QSettings()
            s.setValue("/PythonPlugins/cleaner_polygons_for_eudr", True)
            s.setValue("/PythonPlugins/dlvt_cleaner", True)
        except Exception:
            pass

    def unload(self):
        try:
            if hasattr(self.iface, "initializationCompleted"):
                self.iface.initializationCompleted.disconnect(self.initProcessing)
        except Exception:
            pass

        if self.provider is not None:
            try:
                reg = QgsApplication.processingRegistry()
                if reg is not None and reg.providerById("dlvt_cleaner") is not None:
                    reg.removeProvider(self.provider)
            except Exception:
                pass
            self.provider = None

        for act in self.actions:
            try:
                self.iface.removePluginVectorMenu(self.menu_name, act)
            except Exception:
                pass
            try:
                self.iface.removeToolBarIcon(act)
            except Exception:
                pass
        self.actions = []

        if self.dialog is not None:
            try:
                self.dialog.close()
            except Exception:
                pass
            self.dialog = None

    def run(self, tab_index=0):
        from .ui.main_dialog import DLVTCleanerDialog
        if self.dialog is None:
            self.dialog = DLVTCleanerDialog(self.iface)
        self.dialog.tabs.setCurrentIndex(tab_index)
        self.dialog.show()
        self.dialog.raise_()
        self.dialog.activateWindow()
