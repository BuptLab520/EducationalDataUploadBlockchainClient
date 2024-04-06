import json
import time

from PySide6.QtWidgets import QTableWidgetItem
from eth_account import Account
from hdwallet import HDWallet, BIP44HDWallet
from hdwallet.cryptocurrencies import EthereumMainnet
from qfluentwidgets import ToolTipFilter, qconfig, PushButton
from qframelesswindow import FramelessWindow
from web3 import Web3

from common.LRCertContract import LRCertContract
from common.SQLiteUtil import SqliteTool
from common.config import cfg
from common.my_logger import my_logger as logger
from common.public import set_stylesheet, show_dialog, show_toast, show_loading, hide_loading
from common.utils import parent_address_to_mnemonic, \
    mnemonic_to_child_account, get_list_hash, get_encrypt_dict
from components.custom_titlebar import CustomTitleBar
from view.navigation_interface import NavigationInterface
from view.setting_interface import SettingInterface
from view.main_window.ui_main_window import Ui_MainWindow


class MainWindow(FramelessWindow):
    def __init__(self, mnemonic_string=None):
        super().__init__()
        self.mnemonic_string = mnemonic_string

        logger.debug('init main window')
        self.setTitleBar(CustomTitleBar(self))
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.settingInterface = SettingInterface(self)
        self.navigation_interface = NavigationInterface(parent=self)
        set_stylesheet(self, 'main_window')
        cfg.themeChanged.connect(lambda: set_stylesheet(self, 'main_window'))
        # 把窗口放在屏幕中间
        self.move((self.screen().size().width() - self.width()) / 2,
                  (self.screen().size().height() - self.height()) / 2)

        # 初始化
        self.init()
        # 组件绑定
        self.bind_event()
        # 初始化导航栏界面
        self.init_navigation()
        # 初始化注册界面
        self.init_register_page()
        # 初始化上链界面
        self.init_upload_blockchain_page()
        # 初始化我的界面
        self.init_mine_page()
        # 初始化设置界面
        self.init_setting_page()

    def init(self):
        # 初始化基本信息
        self.mySqlite = SqliteTool()
        hdwallet = HDWallet(cryptocurrency=EthereumMainnet, use_default_path=True)
        hdwallet.from_mnemonic(
            mnemonic=self.mnemonic_string, language="english", passphrase=None
        )
        self.private_key = hdwallet.dumps()['private_key']
        self.public_key = hdwallet.dumps()['public_key']
        self.address = hdwallet.dumps()['addresses']['p2pkh']

        self.endpoint_list = [
            {
                'uri': 'https://eth-sepolia.g.alchemy.com/v2/S8F7dBiiLj3g-jdoMTSfWvNwiCkDQvog',
                'label': '以太坊测试网Sepolia',
                'contract_address': '0x7b2A9105CAeA791D46Bd968BD660e40C7fD8B89D',
            },
            {
                'uri': 'http://127.0.0.1:8545',
                'label': '以太坊本地测试网',
                'contract_address': '0x20f35fB98c90EfC10164B0C7264133140AA22952',
            },
        ]

        self.parent_address_list = []
        for i in range(5):
            account = mnemonic_to_child_account(self.mnemonic_string, i)
            parent_address = account['address']

            mnemonic_string = parent_address_to_mnemonic(parent_address)
            first_child_address = mnemonic_to_child_account(mnemonic_string, 0)['address']
            self.parent_address_list.append({
                'parent_address': parent_address,
                'mnemonic_string': mnemonic_string,
                'first_child_address': first_child_address,
                'is_used': "未使用",
            })

    def bind_event(self):
        pass

    def init_navigation(self):
        # 导航界面载入
        self.ui.main_layout.insertWidget(0, self.navigation_interface)
        # 绑定导航栏切换
        self.ui.stackedWidget.currentChanged.connect(self.on_current_interface_changed)
        self.navigation_interface.index_changed.connect(self.ui.stackedWidget.setCurrentIndex)
        self.on_current_interface_changed(0)

    def on_current_interface_changed(self, index):
        widget = self.ui.stackedWidget.widget(index)
        self.navigation_interface.setCurrentItem(widget.objectName())

    def init_register_page(self):
        self.ui.pivot.addItem(
            routeKey=self.ui.register_degree_page.objectName(),
            text='学位信息上链',
            onClick=lambda: self.ui.registerStackedWidget.setCurrentWidget(self.ui.register_degree_page)
        )
        self.ui.pivot.addItem(
            routeKey=self.ui.register_course_page.objectName(),
            text='课程信息上链',
            onClick=lambda: self.ui.registerStackedWidget.setCurrentWidget(self.ui.register_course_page)
        )
        self.ui.pivot.addItem(
            routeKey=self.ui.register_contest_page.objectName(),
            text='竞赛信息上链',
            onClick=lambda: self.ui.registerStackedWidget.setCurrentWidget(self.ui.register_contest_page)
        )
        self.ui.registerStackedWidget.currentChanged.connect(self.onCurrentIndexChanged)
        self.ui.registerStackedWidget.setCurrentWidget(self.ui.register_degree_page)
        self.ui.pivot.setCurrentItem(self.ui.register_degree_page.objectName())
        self.ui.DegreeRegisterButton.clicked.connect(self.degree_upload_blockchain)
        self.ui.CourseRegisterButton.clicked.connect(self.course_upload_blockchain)
        self.ui.ContestRegisterButton.clicked.connect(self.contest_upload_blockchain)

    def onCurrentIndexChanged(self, index):
        widget = self.ui.registerStackedWidget.widget(index)
        self.ui.pivot.setCurrentItem(widget.objectName())

    def degree_register(self):
        insert_sql = 'insert into degree (' \
                     'identity, name, degree, graduate_school,' \
                     'academy, major, start_time, end_time,' \
                     'time, cert_num, authenticator, student_public_key,'\
                     'state' \
                     ') values (?,?,?,?,?,?,?,?,?,?,?,?,?)'
        insert_value = (
            self.ui.LineEditDegree_1.text(),
            self.ui.LineEditDegree_2.text(),
            self.ui.LineEditDegree_3.text(),
            self.ui.LineEditDegree_4.text(),
            self.ui.LineEditDegree_5.text(),
            self.ui.dateEditDegree_1.date().toString("yyyy-MM-dd"),
            self.ui.dateEditDegree_2.date().toString("yyyy-MM-dd"),
            self.ui.dateEditDegree_3.date().toString("yyyy-MM-dd"),
            self.ui.LineEditDegree_6.text(),
            self.ui.LineEditDegree_7.text(),
            self.ui.LineEditDegree_8.text(),
            self.ui.LineEditDegree_9.text(),
            "未上链"
        )
        self.mySqlite.operate_one(insert_sql, insert_value)

    def init_upload_blockchain_page(self):
        table = self.ui.TableWidget
        table.setBorderVisible(True)
        table.setBorderRadius(8)

        table.setWordWrap(False)
        table.setRowCount(60)
        table.setColumnCount(13)
        songInfos = [
            ['シアワセ', 'aiko', '秘密', '2008', '5:25'],
            ['なんでもないや', 'RADWIMPS', '君の名は。', '2016', '3:16'],
            ['恋をしたのは', 'aiko', '恋をしたのは', '2016', '6:02'],
            ['シアワセ', 'aiko', '秘密', '2008', '5:25'],
            ['なんでもないや', 'RADWIMPS', '君の名は。', '2016', '3:16'],
            ['恋をしたのは', 'aiko', '恋をしたのは', '2016', '6:02'],
            ['シアワセ', 'aiko', '秘密', '2008', '5:25'],
            ['なんでもないや', 'RADWIMPS', '君の名は。', '2016', '3:16'],
            ['恋をしたのは', 'aiko', '恋をしたのは', '2016', '6:02'],
            ['シアワセ', 'aiko', '秘密', '2008', '5:25'],
            ['なんでもないや', 'RADWIMPS', '君の名は。', '2016', '3:16'],
            ['恋をしたのは', 'aiko', '恋をしたのは', '2016', '6:02'],
            ['シアワセ', 'aiko', '秘密', '2008', '5:25'],
            ['なんでもないや', 'RADWIMPS', '君の名は。', '2016', '3:16'],
            ['恋をしたのは', 'aiko', '恋をしたのは', '2016', '6:02'],
            ['シアワセ', 'aiko', '秘密', '2008', '5:25'],
            ['なんでもないや', 'RADWIMPS', '君の名は。', '2016', '3:16'],
            ['恋をしたのは', 'aiko', '恋をしたのは', '2016', '6:02'],
            ['シアワセ', 'aiko', '秘密', '2008', '5:25'],
            ['なんでもないや', 'RADWIMPS', '君の名は。', '2016', '3:16'],
            ['恋をしたのは', 'aiko', '恋をしたのは', '2016', '6:02'],
            ['シアワセ', 'aiko', '秘密', '2008', '5:25'],
            ['なんでもないや', 'RADWIMPS', '君の名は。', '2016', '3:16'],
            ['恋をしたのは', 'aiko', '恋をしたのは', '2016', '6:02'],
        ]
        for i, songInfo in enumerate(songInfos):
            for j in range(5):
                table.setItem(i, j, QTableWidgetItem(songInfo[j]))
        table.setHorizontalHeaderLabels(['Title', 'Artist', 'Album', 'Year', 'Duration'])

    def degree_upload_blockchain(self):
        degree_list = self.get_degree_list()
        degree_dict = self.get_degree_dict()
        parent_address = self.ui.LineEditDegree_9.text()
        degree_hash = get_list_hash(degree_list)
        mnemonic_string = parent_address_to_mnemonic(parent_address)
        child_account = self.get_next_child_account(mnemonic_string)

        child_private_key = child_account['private_key']
        child_public_key = child_account['public_key']
        child_address = child_account['address']

        encrypt_degree = get_encrypt_dict(degree_dict, child_public_key)
        # decrypt_degree = get_decrypt_dict(encrypt_degree, child_private_key)
        try:
            tx_hash = self.LRCertContract.store_LRCert(degree_hash, encrypt_degree, child_address)
            print(tx_hash)
            show_dialog(self, '学位信息上链成功！')
        except Exception as e:
            logger.error(e)
            show_dialog(self, '学位信息上链失败！')
            return

    def get_degree_list(self):
        return [
            self.ui.LineEditDegree_1.text(),
            self.ui.LineEditDegree_2.text(),
            self.ui.LineEditDegree_3.text(),
            self.ui.LineEditDegree_4.text(),
            self.ui.LineEditDegree_5.text(),
            self.ui.dateEditDegree_1.date().toString("yyyy-MM-dd"),
            self.ui.dateEditDegree_2.date().toString("yyyy-MM-dd"),
            self.ui.dateEditDegree_3.date().toString("yyyy-MM-dd"),
            self.ui.LineEditDegree_6.text(),
            self.ui.LineEditDegree_7.text(),
            self.ui.LineEditDegree_8.text(),
        ]

    def get_degree_dict(self):
        return {
            "identity": self.ui.LineEditDegree_1.text(),
            "name": self.ui.LineEditDegree_2.text(),
            "degree": self.ui.LineEditDegree_3.text(),
            "graduate_school": self.ui.LineEditDegree_4.text(),
            "academy": self.ui.LineEditDegree_5.text(),
            "major": self.ui.dateEditDegree_1.date().toString("yyyy-MM-dd"),
            "start_time": self.ui.dateEditDegree_2.date().toString("yyyy-MM-dd"),
            "end_time": self.ui.dateEditDegree_3.date().toString("yyyy-MM-dd"),
            "time": self.ui.LineEditDegree_6.text(),
            "cert_num": self.ui.LineEditDegree_7.text(),
            "authenticator": self.ui.LineEditDegree_8.text(),
        }

    def course_upload_blockchain(self):
        course_list = self.get_course_list()
        course_dict = self.get_course_dict()
        parent_address = self.ui.LineEditCourse_10.text()
        course_hash = get_list_hash(course_list)
        mnemonic_string = parent_address_to_mnemonic(parent_address)
        child_account = self.get_next_child_account(mnemonic_string)

        child_private_key = child_account['private_key']
        child_public_key = child_account['public_key']
        child_address = child_account['address']

        encrypt_course = get_encrypt_dict(course_dict, child_public_key)
        # decrypt_course = get_decrypt_dict(course_dict, child_private_key)
        try:
            tx_hash = self.LRCertContract.store_LRCert(course_hash, encrypt_course, child_address)
            print(tx_hash)
            show_dialog(self, '课程信息上链成功！')
        except Exception as e:
            logger.error(e)
            show_dialog(self, '课程信息上链失败！')
            return

    def get_course_list(self):
        return [
            self.ui.LineEditCourse_1.text(),
            self.ui.LineEditCourse_2.text(),
            self.ui.LineEditCourse_3.text(),
            self.ui.LineEditCourse_4.text(),
            self.ui.LineEditCourse_5.text(),
            self.ui.LineEditCourse_6.text(),
            self.ui.LineEditCourse_7.text(),
            self.ui.LineEditCourse_8.text(),
            self.ui.LineEditCourse_9.text(),
            self.ui.dateEditCourse_1.date().toString("yyyy-MM-dd"),
        ]

    def get_course_dict(self):
        return {
            "identity": self.ui.LineEditCourse_1.text(),
            "name": self.ui.LineEditCourse_2.text(),
            "graduate_school": self.ui.LineEditCourse_3.text(),
            "academy": self.ui.LineEditCourse_4.text(),
            "major": self.ui.LineEditCourse_5.text(),
            "course_name": self.ui.LineEditCourse_6.text(),
            "course_num": self.ui.LineEditCourse_7.text(),
            "point": self.ui.LineEditCourse_8.text(),
            "score": self.ui.LineEditCourse_9.text(),
            "time": self.ui.dateEditCourse_1.date().toString("yyyy-MM-dd"),
        }

    def contest_upload_blockchain(self):
        contest_list = self.get_contest_list()
        contest_dict = self.get_contest_dict()
        parent_address = self.ui.LineEditContest_7.text()
        contest_hash = get_list_hash(contest_list)
        mnemonic_string = parent_address_to_mnemonic(parent_address)
        child_account = self.get_next_child_account(mnemonic_string)

        child_private_key = child_account['private_key']
        child_public_key = child_account['public_key']
        child_address = child_account['address']

        encrypt_contest = get_encrypt_dict(contest_dict, child_public_key)
        # decrypt_contest = get_decrypt_dict(contest_dict, child_private_key)
        try:
            tx_hash = self.LRCertContract.store_LRCert(contest_hash, encrypt_contest, child_address)
            print(tx_hash)
            show_dialog(self, '竞赛信息上链成功！')
        except Exception as e:
            logger.error(e)
            show_dialog(self, '竞赛信息上链失败！')
            return

    def get_contest_list(self):
        return [
            self.ui.LineEditContest_1.text(),
            self.ui.LineEditContest_2.text(),
            self.ui.LineEditContest_3.text(),
            self.ui.LineEditContest_4.text(),
            self.ui.dateEditContest_1.date().toString("yyyy-MM-dd"),
            self.ui.LineEditContest_5.text(),
            self.ui.LineEditContest_6.text(),
        ]

    def get_contest_dict(self):
        return {
            "identity": self.ui.LineEditCourse_1.text(),
            "name": self.ui.LineEditCourse_2.text(),
            "contest_name": self.ui.LineEditCourse_3.text(),
            "sponsor": self.ui.LineEditCourse_4.text(),
            "time": self.ui.dateEditCourse_1.date().toString("yyyy-MM-dd"),
            "prize_num": self.ui.LineEditCourse_5.text(),
            "education": self.ui.LineEditCourse_6.text(),
        }

    def init_mine_page(self):
        items = []
        for endpoint in self.endpoint_list:
            items.append(endpoint['label'])
        self.ui.ComboBoxEndPoint.addItems(items)
        self.ui.ComboBoxEndPoint.setCurrentIndex(1)
        self.ui.ComboBoxEndPoint.currentIndexChanged.connect(self.comboBoxEndPointChanged)
        self.comboBoxEndPointChanged(1)

    def comboBoxEndPointChanged(self, index):
        self.endpoint_uri = self.endpoint_list[index]['uri']
        self.contract_address = self.endpoint_list[index]['contract_address']
        self.w3 = Web3(Web3.HTTPProvider(self.endpoint_uri))
        self.LRCertContract = LRCertContract(
            self.endpoint_uri,
            self.contract_address,
            self.private_key
        )
        self.balance = str(Web3.from_wei(self.w3.eth.get_balance(self.address), 'ether'))
        self.ui.SubtitleLabelAddress.setText(self.address)
        self.ui.SubtitleLabelBalance.setText(self.balance)
        for index, parent_address in enumerate(self.parent_address_list):
            flag = self.check_address_is_used(parent_address['first_child_address'])
            if flag is False:
                break
            self.parent_address_list[index]['is_used'] = "已使用"
        table = self.ui.TableWidgetAddress
        table.setBorderVisible(True)
        table.setBorderRadius(8)
        table.setWordWrap(False)
        table.setRowCount(len(self.parent_address_list))
        table.setColumnWidth(0, 400)
        # table.setColumnWidth(1, 100)
        # table.setColumnCount(2)
        # table.setHorizontalHeaderLabels(['学生身份标识', '使用情况'])
        for i, parent_address in enumerate(self.parent_address_list):
            table.setItem(i, 0, QTableWidgetItem(parent_address['parent_address']))
            table.setItem(i, 1, QTableWidgetItem(parent_address['is_used']))

    def get_next_child_account(self, mnemonic_string):
        index = 0
        while True:
            child_account = mnemonic_to_child_account(mnemonic_string, index)
            child_address = child_account['address']
            if self.check_address_is_used(child_address) is False:
                return child_account
            index += 1

    def check_address_is_used(self, child_address):
        res = self.LRCertContract.get_LRCert2(child_address)
        if not res:
            return False
        return True

    def init_setting_page(self):
        self.ui.setting_layout.addWidget(self.settingInterface)
        self.settingInterface.logout.connect(self.logout)

    def logout(self):
        def do_logout():
            self.close()
        show_dialog(self, '退出登录', '提示', do_logout)
