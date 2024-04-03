from qframelesswindow import FramelessDialog
from common.public import set_window_center, set_stylesheet, show_dialog, show_loading
from view.restore_wallet.restore_wallet import RestoreWalletWindow
from view.create_wallet.ui_create_wallet import Ui_Dialog
from hdwallet.utils import generate_mnemonic
import pyperclip

class CreateWalletWindow(FramelessDialog):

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
        self.ui.TextEdit.setReadOnly(True)
        self.ui.PasswordLineEdit_1.setReadOnly(True)
        self.ui.PasswordLineEdit_2.setReadOnly(True)
        self.ui.PasswordLineEdit_3.setReadOnly(True)
        self.ui.PasswordLineEdit_4.setReadOnly(True)
        self.ui.PasswordLineEdit_5.setReadOnly(True)
        self.ui.PasswordLineEdit_6.setReadOnly(True)
        self.ui.PasswordLineEdit_7.setReadOnly(True)
        self.ui.PasswordLineEdit_8.setReadOnly(True)
        self.ui.PasswordLineEdit_9.setReadOnly(True)
        self.ui.PasswordLineEdit_10.setReadOnly(True)
        self.ui.PasswordLineEdit_11.setReadOnly(True)
        self.ui.PasswordLineEdit_12.setReadOnly(True)

        mnemonic = generate_mnemonic(language="english", strength=128)
        mnemonic_list = mnemonic.split()
        self.mnemonic = mnemonic
        self.ui.PasswordLineEdit_1.setText(mnemonic_list[0])
        self.ui.PasswordLineEdit_2.setText(mnemonic_list[1])
        self.ui.PasswordLineEdit_3.setText(mnemonic_list[2])
        self.ui.PasswordLineEdit_4.setText(mnemonic_list[3])
        self.ui.PasswordLineEdit_5.setText(mnemonic_list[4])
        self.ui.PasswordLineEdit_6.setText(mnemonic_list[5])
        self.ui.PasswordLineEdit_7.setText(mnemonic_list[6])
        self.ui.PasswordLineEdit_8.setText(mnemonic_list[7])
        self.ui.PasswordLineEdit_9.setText(mnemonic_list[8])
        self.ui.PasswordLineEdit_10.setText(mnemonic_list[9])
        self.ui.PasswordLineEdit_11.setText(mnemonic_list[10])
        self.ui.PasswordLineEdit_12.setText(mnemonic_list[11])

    def bind_event(self):
        self.ui.PushButton.clicked.connect(self.open_restore_walet_window)
        self.ui.HyperlinkLabel_1.clicked.connect(self.change_password_visible)
        self.ui.HyperlinkLabel_2.clicked.connect(self.copy_to_clipboard)

    def open_restore_walet_window(self):
        self.restore_walet_window = RestoreWalletWindow(self)
        self.restore_walet_window.show()
        self.hide()

    def change_password_visible(self):
        if self.ui.HyperlinkLabel_1.text() == "显示助记词":
            self.ui.PasswordLineEdit_1.setPasswordVisible(True)
            self.ui.PasswordLineEdit_2.setPasswordVisible(True)
            self.ui.PasswordLineEdit_3.setPasswordVisible(True)
            self.ui.PasswordLineEdit_4.setPasswordVisible(True)
            self.ui.PasswordLineEdit_5.setPasswordVisible(True)
            self.ui.PasswordLineEdit_6.setPasswordVisible(True)
            self.ui.PasswordLineEdit_7.setPasswordVisible(True)
            self.ui.PasswordLineEdit_8.setPasswordVisible(True)
            self.ui.PasswordLineEdit_9.setPasswordVisible(True)
            self.ui.PasswordLineEdit_10.setPasswordVisible(True)
            self.ui.PasswordLineEdit_11.setPasswordVisible(True)
            self.ui.PasswordLineEdit_12.setPasswordVisible(True)
            self.ui.HyperlinkLabel_1.setText("隐藏助记词")
        else:
            self.ui.PasswordLineEdit_1.setPasswordVisible(False)
            self.ui.PasswordLineEdit_2.setPasswordVisible(False)
            self.ui.PasswordLineEdit_3.setPasswordVisible(False)
            self.ui.PasswordLineEdit_4.setPasswordVisible(False)
            self.ui.PasswordLineEdit_5.setPasswordVisible(False)
            self.ui.PasswordLineEdit_6.setPasswordVisible(False)
            self.ui.PasswordLineEdit_7.setPasswordVisible(False)
            self.ui.PasswordLineEdit_8.setPasswordVisible(False)
            self.ui.PasswordLineEdit_9.setPasswordVisible(False)
            self.ui.PasswordLineEdit_10.setPasswordVisible(False)
            self.ui.PasswordLineEdit_11.setPasswordVisible(False)
            self.ui.PasswordLineEdit_12.setPasswordVisible(False)
            self.ui.HyperlinkLabel_1.setText("显示助记词")

    def copy_to_clipboard(self):
        pyperclip.copy(self.mnemonic)
        show_dialog(self, '复制成功！')

    def closeEvent(self, event):
        self.parent().show()