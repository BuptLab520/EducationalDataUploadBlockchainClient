from qframelesswindow import FramelessDialog

from common.SQLiteUtil import SqliteTool
from common.aes import generate_key, decrypt_string
from common.my_logger import my_logger as logger
from common.public import set_window_center, show_dialog, show_loading
from view.login_window.ui_login_window import Ui_Dialog
from view.main_window.main_window import MainWindow
from view.restore_wallet.restore_wallet import RestoreWalletWindow

class LoginWindow(FramelessDialog):
    def __init__(self):
        super().__init__()
        self.stateTooltip = None
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.setFixedSize(self.width(), self.height())
        set_window_center(self)
        self.titleBar.raise_()
        # self.ui.copyright.setText('© Copyright' + f" {YEAR}, {AUTHOR}")
        self.ui.copyright.setText("")
        # set_stylesheet(self, 'login_window')
        # 初始化
        self.init()
        # 组件绑定
        self.bind_event()

    def init(self):
        self.mySqlite = SqliteTool()
        self.ui.PasswordLineEdit.setText("123")

    def bind_event(self):
        self.ui.login.clicked.connect(self.login)
        self.ui.forgetPassword.clicked.connect(self.open_restore_walet_window)

    def login(self):
        password = self.ui.PasswordLineEdit.text()
        if password == '':
            show_dialog(self, '请填写密码！')
            return

        # 查询加密后的助记词
        select_sql = "select encrypted_mnemonic from account where id = 1"
        query_data = self.mySqlite.query_one(select_sql)
        encrypted_mnemonic = query_data[0]
        key = generate_key(password)
        try:
            mnemonic_string = decrypt_string(encrypted_mnemonic, key)
        except Exception as e:
            logger.error(e)
            show_dialog(self, '密码错误！')
            return

        # 登录成功，进入主界面
        main_window = MainWindow(mnemonic_string=mnemonic_string)
        main_window.show()
        show_loading(self, '正在登录...')
        logger.debug('登录成功')
        self.close()

    def open_restore_walet_window(self):
        self.restore_walet_window = RestoreWalletWindow(self)
        self.restore_walet_window.show()
        self.hide()

    def closeEvent(self, event):
        self.mySqlite.close_con()