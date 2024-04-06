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
    create_account_tb_sql = "create table if not exists account(" \
                    "id int primary key," \
                    "encrypted_mnemonic text not null" \
                    ");"
    mySqlite.create_tabel(create_account_tb_sql)
    create_degree_tb_sql = "create table if not exists degree(" \
                    "id integer primary key autoincrement," \
                    "identity text not null," \
                    "name text not null,"\
                    "degree text not null," \
                    "graduate_school text not null," \
                    "academy text not null," \
                    "major text not null," \
                    "start_time text not null," \
                    "end_time text not null," \
                    "time text not null," \
                    "cert_num text not null,"\
                    "authenticator text not null," \
                    "student_public_key text not null," \
                    "state text not null"\
                    ");"
    mySqlite.create_tabel(create_degree_tb_sql)
    select_sql = "select encrypted_mnemonic from account where id = 1"
    account = mySqlite.query_one(select_sql)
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
