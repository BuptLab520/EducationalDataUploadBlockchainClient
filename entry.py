import sys

from PySide6.QtCore import Qt, QTranslator
from PySide6.QtWidgets import QApplication

from common.SQLiteUtil import SqliteTool
from common.my_logger import my_logger as logger
from common.public import show_dialog
from view.login_window.login_window import LoginWindow

# 适配缩放比例
from view.welcome.welcome import WelcomeWindow

QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)

app = QApplication(sys.argv)
app.setAttribute(Qt.AA_DontCreateNativeWidgetSiblings)
translator = QTranslator()
translator.load(f":/resource/i18n/zh.qm")
app.installTranslator(translator)

def main():
    mySqlite = SqliteTool()
    select_sql = "select encrypted_mnemonic from account where id = 1"
    account =mySqlite.query_one(select_sql)
    if account is None:
        welcome_window = WelcomeWindow()
        welcome_window.show()
    else:
        login_window = LoginWindow()
        login_window.show()
    mySqlite.close_con()
    app.exec()

try:
    main()
except Exception as e:
    logger.error(e)
    show_dialog(parent=None, content='程序出现异常，请尝试重新运行！')
