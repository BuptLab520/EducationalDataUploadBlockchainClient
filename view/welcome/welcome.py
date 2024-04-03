from qframelesswindow import FramelessDialog
from common.public import set_window_center, set_stylesheet, show_dialog, show_loading
from view.create_wallet.create_wallet import CreateWalletWindow
from view.restore_wallet.restore_wallet import RestoreWalletWindow
from view.welcome.ui_welcome import Ui_Dialog


class WelcomeWindow(FramelessDialog):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.stateTooltip = None
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.setFixedSize(self.width(), self.height())
        set_window_center(self)
        self.titleBar.raise_()
        # 初始化
        self.init()
        # 组件绑定
        self.bind_event()

    def init(self):
        self.ui.PushButton_1.clicked.connect(self.open_create_wallet_window)
        self.ui.PushButton_2.clicked.connect(self.open_restore_wallet_window)
        pass

    def bind_event(self):
        pass

    def open_create_wallet_window(self):
        if self.ui.CheckBox_1.isChecked():
            self.create_walet_window = CreateWalletWindow(self)
            self.create_walet_window.show()
            self.hide()
        else:
            show_dialog(self, '请同意服务条款！')

    def open_restore_wallet_window(self):
        if self.ui.CheckBox_1.isChecked():
            self.restore_wallet_window = RestoreWalletWindow(self)
            self.restore_wallet_window.show()
            self.hide()
        else:
            show_dialog(self, '请同意服务条款！')

