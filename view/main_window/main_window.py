from qfluentwidgets import ToolTipFilter, qconfig
from qframelesswindow import FramelessWindow

from common.config import cfg
from common.my_logger import my_logger as logger
from common.public import set_stylesheet, show_dialog, show_toast, show_loading, hide_loading
from components.custom_titlebar import CustomTitleBar
from view.navigation_interface import NavigationInterface
from view.setting_interface import SettingInterface
from view.main_window.ui_main_window import Ui_MainWindow


class MainWindow(FramelessWindow):
    def __init__(self, mnemonic_string=None):
        super().__init__()
        self.mnemonic_string = mnemonic_string

        self.settingInterface = None
        self.navigation_interface = None
        self.StateTooltip = None
        logger.debug('init main window')
        # self.setTitleBar(StandardTitleBar(self))
        self.setTitleBar(CustomTitleBar(self))
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        # set_stylesheet(self, 'main_window')
        cfg.themeChanged.connect(lambda: set_stylesheet(self, 'main_window'))
        # 把窗口放在屏幕中间
        self.move((self.screen().size().width() - self.width()) / 2,
                  (self.screen().size().height() - self.height()) / 2)

        # 初始化导航栏界面
        self.init_navigation()
        # 初始化设置界面
        self.init_setting_page()
        #
        self.init()
        # 组件绑定
        self.bind_event()

    def init_navigation(self):
        logger.debug('init navigation')
        self.navigation_interface = NavigationInterface(parent=self)
        # 导航界面载入
        self.ui.main_layout.insertWidget(0, self.navigation_interface)
        # 绑定导航栏切换
        self.ui.stackedWidget.currentChanged.connect(self.on_current_interface_changed)
        self.navigation_interface.index_changed.connect(self.ui.stackedWidget.setCurrentIndex)
        self.on_current_interface_changed(0)

    def init_setting_page(self):
        logger.debug('init setting page')
        self.settingInterface = SettingInterface(self)
        self.ui.setting_layout.addWidget(self.settingInterface)
        self.settingInterface.logout.connect(self.logout)

    def init(self):
        items = ['学士学位', '硕士学位', '博士学位']
        self.ui.ComboBox.addItems(items)
        self.ui.ComboBox.setCurrentIndex(0)

    def bind_event(self):
        logger.debug('bind event')

    def on_current_interface_changed(self, index):
        widget = self.ui.stackedWidget.widget(index)
        self.navigation_interface.setCurrentItem(widget.objectName())

    def logout(self):
        def do_logout():
            qconfig.set(cfg.password, '')
            qconfig.set(cfg.auto_login, False)
            self.close()

        show_dialog(self, '退出登录', '提示', do_logout)
