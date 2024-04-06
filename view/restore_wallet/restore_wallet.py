from eth_account import Account
from hdwallet import HDWallet
from hdwallet.cryptocurrencies import EthereumMainnet

from common.my_logger import my_logger as logger
from common.SQLiteUtil import SqliteTool
from common.aes import generate_key, encrypt_string
from view.main_window.main_window import MainWindow
from view.restore_wallet.ui_restore_wallet import Ui_Dialog
from qframelesswindow import FramelessDialog
from common.public import set_window_center, set_stylesheet, show_dialog


class RestoreWalletWindow(FramelessDialog):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.stateTooltip = None
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.setFixedSize(self.width(), self.height())
        set_window_center(self)
        self.titleBar.raise_()
        set_stylesheet(self, 'restore_wallet')
        # 初始化
        self.init()
        # 组件绑定
        self.bind_event()

    def init(self):
        self.mySqlite = SqliteTool()

        self.ui.PasswordLineEdit_1.setText("mad")
        self.ui.PasswordLineEdit_2.setText("rigid")
        self.ui.PasswordLineEdit_3.setText("fence")
        self.ui.PasswordLineEdit_4.setText("over")
        self.ui.PasswordLineEdit_5.setText("poem")
        self.ui.PasswordLineEdit_6.setText("space")
        self.ui.PasswordLineEdit_7.setText("rough")
        self.ui.PasswordLineEdit_8.setText("destroy")
        self.ui.PasswordLineEdit_9.setText("cancel")
        self.ui.PasswordLineEdit_10.setText("task")
        self.ui.PasswordLineEdit_11.setText("aware")
        self.ui.PasswordLineEdit_12.setText("ocean")
        self.ui.PasswordLineEdit_13.setText("123")
        self.ui.PasswordLineEdit_14.setText("123")
        pass

    def bind_event(self):
        self.ui.PushButton.clicked.connect(self.restore_wallet)
        pass

    def restore_wallet(self):
        # 检查助记词
        mnemonic_list = self.get_mnemonic_list()
        for mnemonic in mnemonic_list:
            if mnemonic == '':
                show_dialog(self, '请填写助记词！')
                return

        # 密码
        password = self.ui.PasswordLineEdit_13.text()
        confirm_password = self.ui.PasswordLineEdit_14.text()
        if password == '' or confirm_password == '':
            show_dialog(self, '请填写密码！')
            return
        if password != confirm_password:
            show_dialog(self, '密码不一致！')
            return

        # 尝试使用助记词恢复账户
        mnemonic_string = ' '.join(mnemonic_list)
        # Account.enable_unaudited_hdwallet_features()
        try:
            # Account.from_mnemonic(mnemonic_string)
            hdwallet = HDWallet(cryptocurrency=EthereumMainnet, use_default_path=True)
            hdwallet.from_mnemonic(
                mnemonic=mnemonic_string, language="english", passphrase=None
            )
        except Exception as e:
            logger.error(e)
            show_dialog(self, '账户恢复失败！')
            return

        # 使用密码加密助记词
        key = generate_key(password)
        encrypted_message = encrypt_string(mnemonic_string, key)

        # 查询是否已经存入
        select_sql = "select encrypted_mnemonic from account where id = 1"
        account = self.mySqlite.query_one(select_sql)
        if account is None:
            insert_sql = 'insert into account values(?,?)'
            insert_value = (1, encrypted_message)
            self.mySqlite.operate_one(insert_sql, insert_value)
        else:
            update_sql = "update account set encrypted_mnemonic=? where id = 1"
            update_value = (encrypted_message)
            self.mySqlite.operate_one(update_sql, update_value)

        # 恢复成功，进入主界面
        main_window = MainWindow(mnemonic_string=mnemonic_string)
        main_window.show()
        self.hide()

    def get_mnemonic_list(self):
        mnemonic_list = []
        mnemonic_list.append(self.ui.PasswordLineEdit_1.text())
        mnemonic_list.append(self.ui.PasswordLineEdit_2.text())
        mnemonic_list.append(self.ui.PasswordLineEdit_3.text())
        mnemonic_list.append(self.ui.PasswordLineEdit_4.text())
        mnemonic_list.append(self.ui.PasswordLineEdit_5.text())
        mnemonic_list.append(self.ui.PasswordLineEdit_6.text())
        mnemonic_list.append(self.ui.PasswordLineEdit_7.text())
        mnemonic_list.append(self.ui.PasswordLineEdit_8.text())
        mnemonic_list.append(self.ui.PasswordLineEdit_9.text())
        mnemonic_list.append(self.ui.PasswordLineEdit_10.text())
        mnemonic_list.append(self.ui.PasswordLineEdit_11.text())
        mnemonic_list.append(self.ui.PasswordLineEdit_12.text())
        return mnemonic_list

    def closeEvent(self, event):
        self.mySqlite.close_con()
        self.parent().show()