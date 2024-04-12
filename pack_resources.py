# -*- coding: utf-8 -*-
# 用于运行前编译pyside的资源文件和ui文件
import os

os.system("pyside6-rcc resource/resource.qrc -o resource_rc.py")  # 编译资源文件
os.system("pyside6-uic view/login_window/login_window.ui -o view/login_window/ui_login_window.py")  # 编译ui文件
os.system("pyside6-uic view/main_window/main_window.ui -o view/main_window/ui_main_window.py")  # 编译ui文件
os.system("pyside6-uic view/restore_wallet/restore_wallet.ui -o view/restore_wallet/ui_restore_wallet.py")  # 编译ui文件
os.system("pyside6-uic view/welcome/welcome.ui -o view/welcome/ui_welcome.py")  # 编译ui文件
os.system("pyside6-uic view/create_wallet/create_wallet.ui -o view/create_wallet/ui_create_wallet.py")  # 编译ui文件
os.system("pyside6-uic view/share/share.ui -o view/share/ui_share.py")  # 编译ui文件
