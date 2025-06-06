import time
from functools import partial
import qrcode  # 添加二维码生成库
from io import BytesIO  # 用于内存中处理图片
import json

from PIL import Image
from pyzbar.pyzbar import decode
from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QTableWidgetItem, QHeaderView, QCheckBox

from hdwallet import HDWallet
from hdwallet.cryptocurrencies import EthereumMainnet
from qframelesswindow import FramelessWindow
from web3 import Web3

from common.LEContract import LEContract
from common.LRCertContract import LRCertContract
from common.SEContract import SEContract
from common.SQLiteUtil import SqliteTool
from common.config import cfg
from common.my_logger import my_logger as logger
from common.public import set_stylesheet, show_dialog
from common.utils import parent_address_to_mnemonic, \
    mnemonic_to_child_account, get_list_hash, get_encrypt_dict, get_decrypt_dict, get_hide_data, \
    get_encrypt_hide_data_list, get_decrypt_hide_data_list, get_dict_hash
from components.custom_titlebar import CustomTitleBar
from common.dns import get_txt_records
from common.ipfs import IPFSHandler
from view.navigation_interface import NavigationInterface
from view.setting_interface import SettingInterface
from view.main_window.ui_main_window import Ui_MainWindow
from view.share.share import ShareWindow


class MainWindow(FramelessWindow):
    def __init__(self, mnemonic_string=None):
        super().__init__()
        # 获取传来的助记词
        self.mnemonic_string = mnemonic_string

        logger.debug('init main window')
        self.setTitleBar(CustomTitleBar(self))
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.settingInterface = SettingInterface(self)
        self.navigation_interface = NavigationInterface(parent=self)
        set_stylesheet(self, 'main_window')
        cfg.themeChanged.connect(lambda: set_stylesheet(self, 'main_window'))
        self.index = 0
        # 把窗口放在屏幕中间
        self.move((self.screen().size().width() - self.width()) / 2,
                  (self.screen().size().height() - self.height()) / 2)

        # 初始化
        self.init()
        # 组件绑定
        self.bind_event()
        # 初始化我的界面
        self.init_mine_page()
        # 初始化导航栏界面
        self.init_navigation()
        # 初始化注册界面
        self.init_register_page()
        # 初始化上链界面
        self.init_upload_blockchain_page()
        # 初始化查询界面
        self.init_query_page()
        # 初始化共享界面
        self.init_share_page()
        # 初始化验证界面
        self.init_verify_page()
        # 初始化设置界面
        self.init_setting_page()

    def init(self):
        # 数据库配置类初始化
        self.mySqlite = SqliteTool()

        # 钱包基本信息初始化：私钥、公钥、地址
        hdwallet = HDWallet(cryptocurrency=EthereumMainnet, use_default_path=True)
        hdwallet.from_mnemonic(
            mnemonic=self.mnemonic_string, language="english", passphrase=None
        )
        self.private_key = hdwallet.dumps()['private_key']
        self.public_key = hdwallet.dumps()['public_key']
        self.address = hdwallet.dumps()['addresses']['p2pkh']

        # 配置项初始化：节点列表（区块链名称、节点uri、合约地址）
        self.endpoint_list = [
            # {
            #     'uri': 'https://eth-sepolia.g.alchemy.com/v2/S8F7dBiiLj3g-jdoMTSfWvNwiCkDQvog',
            #     'label': '以太坊测试网Sepolia',
            #     'le_contract_address': '0xD762EE0F7C0298F122dB505768e830265b1A12C1',
            #     'se_contract_address': '0x8F4c782F3449E32A73480d937EcA94fC04a6D480',
            # },
            {
                'uri': 'http://127.0.0.1:8545',
                'label': '以太坊本地测试网',
                'le_contract_address': '0x0CA52b9B9c5f5C8b82CE1B962ab79Bc16dbFEb5C',
                'se_contract_address': '0xB662970e0275f2375376d88dF663E2ae9385d2D0',
            },
        ]

        # 从config.json中读取域名列表
        try:
            with open('config.json', 'r', encoding='utf-8') as f:
                config = json.load(f)
                self.domain_list = config.get('domain_list', [])
        except Exception as e:
            logger.error(f"读取域名列表失败: {e}")
            self.domain_list = []

        self.trust_address_list = {}

        # 通过 dns 获取各个教育机构的官网域名的TXT记录列表，作为教育机构的信任地址列表
        for domain in self.domain_list:
            txt_values = get_txt_records(domain)
            for txt_value in txt_values:
                self.trust_address_list[txt_value] = domain

        self.ipfs = IPFSHandler()

        # 教育数据类型列表
        self.data_type_list = [
            {
                'label': "学位信息",
                'value': "degree",
            },
            {
                'label': "课程信息",
                'value': "course",
            },
            {
                'label': "竞赛信息",
                'value': "contest",
            },
        ]

        # 验证结果类型列表
        self.verification_result_list = [
            {
                'label': "全部",
                'value': "both",
            },
            {
                'label': "真实",
                'value': "true",
            },
            {
                'label': "虚假",
                'value': "false",
            },
        ]

        # 教育数据存储表
        self.data_dict = {
            'degree': {},
            'course': {},
            'contest': {},
        }

        # 教育数据配置表
        self.data_configuration_dict = {
            'degree': {
                'size': {
                    'width': 1261,
                    'height': 593,
                },
                'field': {
                    'identity': {
                        'name': '身份证号',
                        'width': 140,
                        'is_selected': False,
                    },
                    'name': {
                        'name': '姓名',
                        'width': 70,
                        'is_selected': False,
                    },
                    'degree': {
                        'name': '学位',
                        'width': 70,
                        'is_selected': False,
                    },
                    'graduate_school': {
                        'name': '毕业院校',
                        'width': 110,
                        'is_selected': False,
                    },
                    'academy': {
                        'name': '学院',
                        'width': 100,
                        'is_selected': False,
                    },
                    'major': {
                        'name': '专业',
                        'width': 120,
                        'is_selected': False,
                    },
                    'start_time': {
                        'name': '入学时间',
                        'width': 90,
                        'is_selected': False,
                    },
                    'end_time': {
                        'name': '毕业时间',
                        'width': 90,
                        'is_selected': False,
                    },
                    'degree_time': {
                        'name': '颁发时间',
                        'width': 90,
                        'is_selected': False,
                    },
                    'cert_num': {
                        'name': '证书编号',
                        'width': 140,
                        'is_selected': False,
                    },
                    'authenticator': {
                        'name': '校长姓名',
                        'width': 70,
                        'is_selected': False,
                    },
                }
            },
            'course': {
                'size': {
                    'width': 1121,
                    'height': 593,
                },
                'field': {
                    'identity': {
                        'name': '身份证号',
                        'width': 140,
                        'is_selected': False,
                    },
                    'name': {
                        'name': '姓名',
                        'width': 70,
                        'is_selected': False,
                    },
                    'graduate_school': {
                        'name': '毕业院校',
                        'width': 110,
                        'is_selected': False,
                    },
                    'academy': {
                        'name': '学院',
                        'width': 100,
                        'is_selected': False,
                    },
                    'major': {
                        'name': '专业',
                        'width': 120,
                        'is_selected': False,
                    },
                    'course_name': {
                        'name': '课程名称',
                        'width': 120,
                        'is_selected': False,
                    },
                    'course_num': {
                        'name': '课程编号',
                        'width': 100,
                        'is_selected': False,
                    },
                    'point': {
                        'name': '学分',
                        'width': 50,
                        'is_selected': False,
                    },
                    'score': {
                        'name': '分数',
                        'width': 50,
                        'is_selected': False,
                    },
                    'course_time': {
                        'name': '考核时间',
                        'width': 90,
                        'is_selected': False,
                    },
            },
            },
            'contest': {
                'size': {
                    'width': 961,
                    'height': 593,
                },
                'field': {
                    'identity': {
                        'name': '身份证号',
                        'width': 140,
                        'is_selected': False,
                    },
                    'name': {
                        'name': '姓名',
                        'width': 70,
                        'is_selected': False,
                    },
                    'contest_name': {
                        'name': '竞赛名称',
                        'width': 120,
                        'is_selected': False,
                    },
                    'sponsor': {
                        'name': '举办单位',
                        'width': 120,
                        'is_selected': False,
                    },
                    'contest_time': {
                        'name': '获奖时间',
                        'width': 90,
                        'is_selected': False,
                    },
                    'prize_num': {
                        'name': '证书编号',
                        'width': 140,
                        'is_selected': False,
                    },
                    'award_level': {
                        'name': '获奖等级',
                        'width': 110,
                        'is_selected': False,
                    },
                },
            },
        }

        # 共享存证存储表
        self.share_data_list = []

        self.window_list = []

    def bind_event(self):
        pass

    def init_navigation(self):
        # 导航栏载入
        self.ui.main_layout.insertWidget(0, self.navigation_interface)
        # 导航栏事件绑定
        self.ui.stackedWidget.currentChanged.connect(self.on_current_interface_changed)
        self.navigation_interface.index_changed.connect(self.ui.stackedWidget.setCurrentIndex)
        # 默认选中导航栏第一个界面
        self.on_current_interface_changed(0)

    def on_current_interface_changed(self, index):
        if index == 2:
            self.select_blockchain_data_1()
        elif index == 3:
            self.select_blockchain_data_2()
        else:
            self.resize(841, 593)
        # 导航栏切换
        widget = self.ui.stackedWidget.widget(index)
        self.navigation_interface.setCurrentItem(widget.objectName())

    def init_register_page(self):
        # 设置头部导航栏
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

        # 头部导航栏事件绑定
        self.ui.registerStackedWidget.currentChanged.connect(self.onCurrentIndexChanged)

        # 设置按钮事件绑定
        self.ui.DegreeRegisterButton.clicked.connect(self.degree_upload_blockchain)
        self.ui.CourseRegisterButton.clicked.connect(self.course_upload_blockchain)
        self.ui.ContestRegisterButton.clicked.connect(self.contest_upload_blockchain)

        # 默认选中头部导航栏第一个，界面显示也是第一个
        self.ui.pivot.setCurrentItem(self.ui.register_degree_page.objectName())
        self.ui.registerStackedWidget.setCurrentWidget(self.ui.register_degree_page)

    def onCurrentIndexChanged(self, index):
        # 导航栏切换
        widget = self.ui.registerStackedWidget.widget(index)
        self.ui.pivot.setCurrentItem(widget.objectName())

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
        ]
        for i, songInfo in enumerate(songInfos):
            for j in range(5):
                table.setItem(i, j, QTableWidgetItem(songInfo[j]))
        table.setHorizontalHeaderLabels(['Title', 'Artist', 'Album', 'Year', 'Duration'])

    def degree_upload_blockchain(self):
        # 从界面中获取数据
        degree_list = self.get_degree_list()
        degree_dict = self.get_degree_dict()
        parent_address = self.ui.LineEditDegree_9.text()

        total_time = 0
        # for i in range(200):
        start_time = time.time()
        # 计算hash
        degree_hash = get_list_hash(degree_list)

        # 获取下一个可用的身份标识及其公钥
        mnemonic_string = parent_address_to_mnemonic(parent_address)
        child_account = self.get_next_child_account(mnemonic_string)
        child_public_key = child_account['public_key']
        child_address = child_account['address']

        # 公钥加密数据
        encrypt_degree = get_encrypt_dict(degree_dict, child_public_key)

        cid = self.ipfs.upload_text(encrypt_degree)

        # 存证上链
        try:
            self.LEContract.store_LE("degree", degree_hash, cid, child_address)
            total_time += time.time() - start_time
            self.get_data_dict()
            show_dialog(self, '学位信息上链成功！')
        except Exception as e:
            logger.error(e)
            show_dialog(self, '学位信息上链失败！')
            return
        logger.info(f"上链时间：{total_time}s")

    def get_degree_list(self):
        return [
            self.ui.LineEditDegree_1.text(),
            self.ui.LineEditDegree_2.text(),
            self.ui.LineEditDegree_3.text(),
            self.ui.LineEditDegree_4.text(),
            self.ui.LineEditDegree_5.text(),
            self.ui.LineEditDegree_6.text(),
            self.ui.dateEditDegree_1.date().toString("yyyy-MM-dd"),
            self.ui.dateEditDegree_2.date().toString("yyyy-MM-dd"),
            self.ui.dateEditDegree_3.date().toString("yyyy-MM-dd"),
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
            "major": self.ui.LineEditDegree_6.text(),
            "start_time": self.ui.dateEditDegree_1.date().toString("yyyy-MM-dd"),
            "end_time": self.ui.dateEditDegree_2.date().toString("yyyy-MM-dd"),
            "degree_time": self.ui.dateEditDegree_3.date().toString("yyyy-MM-dd"),
            "cert_num": self.ui.LineEditDegree_7.text(),
            "authenticator": self.ui.LineEditDegree_8.text(),
        }

    def course_upload_blockchain(self):
        course_list = self.get_course_list()
        course_dict = self.get_course_dict()
        parent_address = self.ui.LineEditCourse_10.text()

        start_time = time.time()
        course_hash = get_list_hash(course_list)
        mnemonic_string = parent_address_to_mnemonic(parent_address)
        child_account = self.get_next_child_account(mnemonic_string)

        child_public_key = child_account['public_key']
        child_address = child_account['address']

        encrypt_course = get_encrypt_dict(course_dict, child_public_key)

        cid = self.ipfs.upload_text(encrypt_course)

        try:
            self.LEContract.store_LE("course", course_hash, cid, child_address)
            logger.info(f"上链时间：{time.time() - start_time}s")
            self.get_data_dict()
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
            "course_time": self.ui.dateEditCourse_1.date().toString("yyyy-MM-dd"),
        }

    def contest_upload_blockchain(self):
        contest_list = self.get_contest_list()
        contest_dict = self.get_contest_dict()
        parent_address = self.ui.LineEditContest_7.text()
        start_time = time.time()
        contest_hash = get_list_hash(contest_list)
        mnemonic_string = parent_address_to_mnemonic(parent_address)
        child_account = self.get_next_child_account(mnemonic_string)

        child_public_key = child_account['public_key']
        child_address = child_account['address']

        encrypt_contest = get_encrypt_dict(contest_dict, child_public_key)

        cid = self.ipfs.upload_text(encrypt_contest)

        try:
            self.LEContract.store_LE("contest", contest_hash, cid, child_address)
            logger.info(f"上链时间：{time.time() - start_time}s")
            self.get_data_dict()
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
            "identity": self.ui.LineEditContest_1.text(),
            "name": self.ui.LineEditContest_2.text(),
            "contest_name": self.ui.LineEditContest_3.text(),
            "sponsor": self.ui.LineEditContest_4.text(),
            "contest_time": self.ui.dateEditContest_1.date().toString("yyyy-MM-dd"),
            "prize_num": self.ui.LineEditContest_5.text(),
            "award_level": self.ui.LineEditContest_6.text(),
        }

    def init_query_page(self):
        # 设置头部导航栏
        self.ui.pivot_2.addItem(
            routeKey=self.ui.learning_evidence_page.objectName(),
            text='学习存证查询',
            onClick=lambda: self.ui.queryStackedWidget.setCurrentWidget(self.ui.learning_evidence_page)
        )
        self.ui.pivot_2.addItem(
            routeKey=self.ui.share_evidence_page.objectName(),
            text='共享存证查询',
            onClick=lambda: self.ui.queryStackedWidget.setCurrentWidget(self.ui.share_evidence_page)
        )

        # 头部导航栏事件绑定
        # self.ui.queryStackedWidget.currentChanged.connect(self.onCurrentIndexChanged)

        # 默认选中头部导航栏第一个，界面显示也是第一个
        self.ui.pivot_2.setCurrentItem(self.ui.learning_evidence_page.objectName())
        self.ui.queryStackedWidget.setCurrentWidget(self.ui.learning_evidence_page)

        # 初始化数据类型下拉框选择项
        data_type_items = []
        for data_type in self.data_type_list:
            data_type_items.append(data_type['label'])
        self.ui.ComboBoxDataType_1.addItems(data_type_items)

        # 初始化验证类型类型下拉框选择项
        verification_result_items = []
        for verification_result in self.verification_result_list:
            verification_result_items.append(verification_result['label'])
        self.ui.ComboBoxVerificationResult_1.addItems(verification_result_items)

        # 数据更新按钮，数据类型下拉框，验证类型下拉框事件绑定
        self.ui.PushButtonQuery.clicked.connect(self.query_blockchain_data)
        self.ui.ComboBoxDataType_1.currentIndexChanged.connect(self.select_blockchain_data_1)
        self.ui.ComboBoxVerificationResult_1.currentIndexChanged.connect(self.select_blockchain_data_1)

        # self.select_blockchain_data_1()
        self.init_query_table()
        self.ui.PushButtonQuery_2.clicked.connect(self.update_shared_data)

    def init_query_table(self):
        # 初始化共享存证表格
        table = self.ui.TableWidgetQuery_2
        # table.setBorderVisible(True)
        # table.setBorderRadius(8)
        # table.setWordWrap(False)
        table.setRowCount(0)  # 初始为空
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(['共享存证地址', '验证码', '查看', '下载'])

        # 设置列宽
        table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        table.setColumnWidth(1, 130)
        table.setColumnWidth(2, 80)

        self.update_shared_data()

    def update_shared_data(self):
        # 更新共享存证表格数据
        table = self.ui.TableWidgetQuery_2
        table.setRowCount(0)  # 清空表格

        for i, data in enumerate(self.share_data_list):
            table.insertRow(i)

            share_id = data['share_id']
            verification_code = data['verification_code']

            table.setItem(i, 0, QTableWidgetItem(share_id))
            table.setItem(i, 1, QTableWidgetItem(verification_code))

            # 添加查看按钮
            btn = QtWidgets.QPushButton('查看')
            btn.clicked.connect(partial(self.find_and_verify_share_data, share_id, verification_code))
            table.setCellWidget(i, 2, btn)

            # 添加下载二维码按钮
            qr_btn = QtWidgets.QPushButton('下载二维码')
            qr_data = {
                'share_evidence_address': share_id,
                'verification_code': verification_code
            }
            qr_btn.clicked.connect(partial(self.export_qrcode, qr_data))
            table.setCellWidget(i, 3, qr_btn)

    def export_qrcode(self, qr_data):
        # 获取当前选中的共享存证数据
        if not qr_data:
            show_dialog(self, '请先选择要导出的共享存证数据！')
            return

        # 生成二维码内容 - 包含地址和验证码
        qr_content = f"共享存证地址: {qr_data['share_evidence_address']}\n验证码: {qr_data['verification_code']}"

        # 生成二维码
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(qr_content)
        qr.make(fit=True)

        # 创建文件保存对话框
        file_dialog = QtWidgets.QFileDialog()
        file_dialog.setAcceptMode(QtWidgets.QFileDialog.AcceptSave)
        file_dialog.setNameFilter("PNG图片 (*.png)")
        file_dialog.setDefaultSuffix("png")
        
        if file_dialog.exec():
            # 获取用户选择的保存路径
            save_path = file_dialog.selectedFiles()[0]
            
            # 保存二维码图片
            img = qr.make_image(fill_color="black", back_color="white")
            img.save(save_path)
            
            show_dialog(self, f'二维码已保存至：{save_path}')
        else:
            show_dialog(self, '已取消保存二维码')

    def select_blockchain_data_1(self):
        table = self.ui.TableWidgetQuery

        date_type_index = self.ui.ComboBoxDataType_1.currentIndex()
        date_type = self.data_type_list[date_type_index]['value']
        # 设置表长宽和窗口长宽
        # table.resize(self.data_configuration_dict[date_type]['size']['width']-150, 391)
        # self.resize(self.data_configuration_dict[date_type]['size']['width'],
        #             self.data_configuration_dict[date_type]['size']['height'])

        verification_result_index = self.ui.ComboBoxVerificationResult_1.currentIndex()
        verification_result = self.verification_result_list[verification_result_index]['value']
        select_verification_result_list = []
        if verification_result == "both":
            for value in self.verification_result_list:
                select_verification_result_list.append(value['value'])
        else:
            select_verification_result_list.append(verification_result)

        # 根据筛选条筛选数据
        data_list = []
        for data in self.data_dict[date_type].values():
            if data['verification_result'] in select_verification_result_list:
                data_list.append(data)

        # 设置表的行列数量和列名
        row = len(data_list)
        column = 0
        header_label_list = []
        header_label_name_list = []
        for field in self.data_configuration_dict[date_type]['field'].keys():
            header_label_list.append(field)
            header_label_name_list.append(self.data_configuration_dict[date_type]['field'][field]['name'])
            column += 1

        table.setRowCount(row)
        table.setColumnCount(column)
        table.setHorizontalHeaderLabels(header_label_name_list)

        # 设置表的列宽
        j = 0
        for field in self.data_configuration_dict[date_type]['field'].keys():
            table.setColumnWidth(j, self.data_configuration_dict[date_type]['field'][field]['width'])
            j += 1

        # 设置表数据
        for i, data in enumerate(data_list):
            for j, key in enumerate(header_label_list):
                item = QTableWidgetItem(data['decrypt_dict'][key])
                if data['verification_result'] == "true":
                    item.setBackground(QColor(208, 255, 208))
                else:
                    item.setBackground(QColor(255, 208, 208))
                table.setItem(i, j, item)
                table.item(i, j).setTextAlignment(Qt.AlignCenter)

    def query_blockchain_data(self):
        try:
            end_point_index = self.ui.ComboBoxEndPoint.currentIndex()
            self.comboBoxEndPointChanged(end_point_index)
            self.select_blockchain_data_1()
            show_dialog(self, '数据更新成功！')
        except Exception as e:
            logger.error(e)
            show_dialog(self, '数据更新失败！')
            return

    def init_share_page(self):
        # 初始化数据类型下拉框选择项
        data_type_items = []
        for data_type in self.data_type_list:
            data_type_items.append(data_type['label'])
        self.ui.ComboBoxDataType_2.addItems(data_type_items)

        # 初始化验证类型类型下拉框选择项
        verification_result_items = []
        for verification_result in self.verification_result_list:
            verification_result_items.append(verification_result['label'])
        self.ui.ComboBoxVerificationResult_2.addItems(verification_result_items)

        # 共享存证生成按钮，数据类型下拉框，验证类型下拉框事件绑定
        self.ui.PushButtonShare.clicked.connect(self.share_blockchain_data)
        self.ui.ComboBoxDataType_2.currentIndexChanged.connect(self.select_blockchain_data_2)
        self.ui.ComboBoxVerificationResult_2.currentIndexChanged.connect(self.select_blockchain_data_2)

    def select_blockchain_data_2(self):
        table = self.ui.TableWidgetShare

        date_type_index = self.ui.ComboBoxDataType_2.currentIndex()
        date_type = self.data_type_list[date_type_index]['value']

        verification_result_index = self.ui.ComboBoxVerificationResult_2.currentIndex()
        verification_result = self.verification_result_list[verification_result_index]['value']
        select_verification_result_list = []
        if verification_result == "both":
            for value in self.verification_result_list:
                select_verification_result_list.append(value['value'])
        else:
            select_verification_result_list.append(verification_result)

        # 根据筛选条筛选数据
        data_list = []
        for data in self.data_dict[date_type].values():
            if data['verification_result'] in select_verification_result_list:
                data_list.append(data)
        self.data_select_list = data_list

        # 设置表的行列数量和列名
        row = len(data_list) + 1
        column = 1
        header_label_list = []
        header_label_name_list = ["数据是否共享"]
        for field in self.data_configuration_dict[date_type]['field'].keys():
            header_label_list.append(field)
            header_label_name_list.append(self.data_configuration_dict[date_type]['field'][field]['name'])
            column += 1

        table.setRowCount(row)
        table.setColumnCount(column)
        table.setHorizontalHeaderLabels(header_label_name_list)

        # 设置表的列宽
        j = 1
        for field in self.data_configuration_dict[date_type]['field'].keys():
            table.setColumnWidth(j, self.data_configuration_dict[date_type]['field'][field]['width'])
            j += 1
        table.setColumnWidth(0, 150)
        # table.resizeColumnToContents(0)

        # 设置表数据
        for i, data in enumerate(data_list):
            checkBox = QCheckBox()
            checkBox.setChecked(data['is_selected'])

            hLayout = QtWidgets.QHBoxLayout()
            hLayout.addWidget(checkBox)
            hLayout.setAlignment(checkBox, Qt.AlignHCenter)
            widget = QtWidgets.QWidget()
            widget.setLayout(hLayout)
            widget.checkBox = checkBox
            widget.hash = data['hash']

            checkBox.stateChanged.connect(self.checkboxStateChanged_1)
            table.setCellWidget(i + 1, 0, widget)

            # table.resizeRowToContents(i + 1)
            for j, key in enumerate(header_label_list):
                item = QTableWidgetItem(data['decrypt_dict'][key])
                if data['verification_result'] == "true":
                    item.setBackground(QColor(208, 255, 208))
                else:
                    item.setBackground(QColor(255, 208, 208))
                table.setItem(i + 1, j + 1, item)
                table.item(i + 1, j + 1).setTextAlignment(Qt.AlignCenter)

        item = QTableWidgetItem("字段是否隐藏")
        table.setItem(0, 0, item)
        table.item(0, 0).setTextAlignment(Qt.AlignCenter)
        # table.resizeRowToContents(0)
        table.verticalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        j = 1
        for field in self.data_configuration_dict[date_type]['field'].keys():
            checkBox = QCheckBox()
            checkBox.setChecked(self.data_configuration_dict[date_type]['field'][field]['is_selected'])

            hLayout = QtWidgets.QHBoxLayout()
            hLayout.addWidget(checkBox)
            hLayout.setAlignment(checkBox, Qt.AlignHCenter)
            widget = QtWidgets.QWidget()
            widget.setLayout(hLayout)
            widget.checkBox = checkBox

            checkBox.stateChanged.connect(self.checkboxStateChanged_2)
            table.setCellWidget(0, j, widget)
            j += 1

    def checkboxStateChanged_1(self):
        table = self.ui.TableWidgetShare
        date_type_index = self.ui.ComboBoxDataType_2.currentIndex()
        date_type = self.data_type_list[date_type_index]['value']
        row = len(self.data_select_list)
        for i in range(row):
            hash = table.cellWidget(i + 1, 0).hash
            is_selected = table.cellWidget(i + 1, 0).checkBox.isChecked()
            self.data_dict[date_type][hash]['is_selected'] = is_selected

    def checkboxStateChanged_2(self):
        table = self.ui.TableWidgetShare
        date_type_index = self.ui.ComboBoxDataType_2.currentIndex()
        date_type = self.data_type_list[date_type_index]['value']
        j = 1
        for field in self.data_configuration_dict[date_type]['field'].keys():
            self.data_configuration_dict[date_type]['field'][field]['is_selected'] = table.cellWidget(0, j).checkBox.isChecked()
            j += 1

    def share_blockchain_data(self):
        hide_data_list = []
        for data_type in self.data_configuration_dict.keys():
            for data in self.data_dict[data_type].values():
                if data['is_selected'] is True:
                    hide_data = get_hide_data(data['decrypt_dict'], self.data_configuration_dict[data_type]['field'])
                    hide_data_list.append(hide_data)

        if len(hide_data_list) == 0:
            show_dialog(self, '请选择需要共享的数据！')
            return

        total_time = 0
        for i in range(1):
            start_time = time.time()
            parent_address = self.parent_address_list[1]
            # 恢复第 next_index 个子地址
            next_index = parent_address['next_index']
            self.parent_address_list[1]['next_index'] += 1
            mnemonic_string = parent_address['mnemonic_string']
            child_account = mnemonic_to_child_account(mnemonic_string, next_index)
            # 第 next_index 个子地址的私钥和身份标识
            child_private_key = child_account['private_key']
            child_address = child_account['address']

            verification_code = child_private_key[:8]
            encrypt_hide_data_list = get_encrypt_hide_data_list(hide_data_list, verification_code)

            joined_str = ','.join(encrypt_hide_data_list)

            cid = self.ipfs.upload_text(joined_str)

            try:
                self.SEContract.store_SE(cid, child_address)
                total_time += time.time() - start_time
                show_dialog(self, '共享存证上链成功！\n共享存证ID：' + child_address + '\n验证码：' + verification_code)
                self.share_data_list.append({
                    'share_id': child_address,
                    'verification_code': verification_code,
                    'decrypt_hide_data_list': hide_data_list
                })
                self.update_shared_data()
            except Exception as e:
                logger.error(e)
                show_dialog(self, '共享存证上链失败！')
                return
        logger.info(f"共享存证上链时间：{total_time}s")

    def init_verify_page(self):
        self.ui.PushButtonFindAndVerify.clicked.connect(self.find_and_verify_share_data)
        self.ui.PushButtonFindAndVerify_2.clicked.connect(self.scan_qrcode_from_image)

    def find_and_verify_share_data(self, learn_sign=None, verification_code=None):
        if learn_sign is None and verification_code is None:
            learn_sign = self.ui.LineEditLearnSign.text()
            verification_code = self.ui.LineEditVerificationCode.text()
        if learn_sign == '':
            show_dialog(self, '请填写共享存证ID！')
            return
        if verification_code == '':
            show_dialog(self, '请填写验证码！')
            return

        try:
            res = self.SEContract.get_SE(learn_sign)
        except Exception as e:
            logger.error(e)
            show_dialog(self, '共享存证查询失败！')
            return

        if len(res) == 0:
            show_dialog(self, '请填写正确的共享存证ID！')
            return

        encrypt_hide_data_list = self.ipfs.download_text(res[0][1]).split(',')

        total_time = 0
        for i in range(1):
            start_time = time.time()
            try:
                decrypt_hide_data_list = get_decrypt_hide_data_list(encrypt_hide_data_list, verification_code)
            except Exception as e:
                logger.error(e)
                show_dialog(self, '验证码错误！')
                return

            # 0xc54171a57291Dc959a957297abd78Aa783558d34
            # 0b34fe5e

            data_list = {
                'degree': [],
                'course': [],
                'contest': [],
            }
            for data in decrypt_hide_data_list:
                dict_hash = get_dict_hash(data)
                res = self.LEContract.get_LE1(dict_hash)
                from_address = res[0]
                data_type = res[1]
                if from_address in self.trust_address_list:
                    verification_result = "true"
                else:
                    verification_result = "false"

                data_list[data_type].append({
                    'decrypt_dict': data,
                    'verification_result': verification_result,
                })
            total_time += time.time() - start_time
            # 验证码正确，显示该共享存证的具体内容
            share_window = ShareWindow(data_list, self.data_configuration_dict)
            self.window_list.append(share_window)
            share_window.show()
            share_window.destroyed.connect(lambda: self.share_windows.remove(share_window))
        logger.info(f"查询共享存证数据时间：{total_time}s")

    def scan_qrcode_from_image(self):
        # 创建文件选择对话框
        file_dialog = QtWidgets.QFileDialog()
        file_dialog.setAcceptMode(QtWidgets.QFileDialog.AcceptOpen)
        file_dialog.setNameFilter("图片文件 (*.png *.jpg *.jpeg)")
        
        if file_dialog.exec():
            # 获取用户选择的图片路径
            image_path = file_dialog.selectedFiles()[0]
            
            try:
                # 打开图片
                image = Image.open(image_path)
                
                # 解码二维码
                decoded_objects = decode(image)
                
                if not decoded_objects:
                    show_dialog(self, '未能识别到二维码！')
                    return
                
                # 获取二维码内容
                qr_content = decoded_objects[0].data.decode('utf-8')
                
                # 解析二维码内容
                try:
                    # 解析格式：共享存证地址: xxx\n验证码: xxx
                    lines = qr_content.split('\n')
                    share_address = lines[0].split(': ')[1]
                    verification_code = lines[1].split(': ')[1]
                    
                    # 自动填充到输入框
                    self.ui.LineEditLearnSign.setText(share_address)
                    self.ui.LineEditVerificationCode.setText(verification_code)
                    
                    # 自动触发验证
                    self.find_and_verify_share_data(learn_sign=share_address, verification_code=verification_code)
                    
                except Exception as e:
                    logger.error(e)
                    show_dialog(self, '二维码格式不正确！')
                    return
                    
            except Exception as e:
                logger.error(e)
                show_dialog(self, '读取图片失败！')
                return
        else:
            show_dialog(self, '已取消选择图片')

    def init_mine_page(self):
        endpoint_items = []
        for endpoint in self.endpoint_list:
            endpoint_items.append(endpoint['label'])
        self.ui.ComboBoxEndPoint.addItems(endpoint_items)
        self.ui.ComboBoxEndPoint.setCurrentIndex(0)
        self.ui.ComboBoxEndPoint.currentIndexChanged.connect(self.comboBoxEndPointChanged)

        self.comboBoxEndPointChanged(0)

    def comboBoxEndPointChanged(self, index):
        # 父地址使用情况
        self.parent_address_list = []
        for i in range(2):
            # 恢复出第 i 个父地址
            account = mnemonic_to_child_account(self.mnemonic_string, i)
            parent_address = account['address']
            # 第 i 个父地址对应的情况
            mnemonic_string = parent_address_to_mnemonic(parent_address)
            self.parent_address_list.append({
                'parent_address': parent_address,
                'mnemonic_string': mnemonic_string,
                'next_index': 0,
            })

        # 从界面中获取选中的区块链、合约地址
        endpoint_uri = self.endpoint_list[index]['uri']
        le_contract_address = self.endpoint_list[index]['le_contract_address']
        se_contract_address = self.endpoint_list[index]['se_contract_address']
        w3 = Web3(Web3.HTTPProvider(endpoint_uri))

        # 恢复合约
        self.LEContract = LEContract(
            w3,
            le_contract_address,
            self.private_key
        )
        self.SEContract = SEContract(
            w3,
            se_contract_address,
            self.private_key
        )
        # 获取余额并显示
        self.balance = str(Web3.from_wei(w3.eth.get_balance(self.address), 'ether'))
        self.ui.SubtitleLabelAddress.setText(self.address)
        self.ui.SubtitleLabelBalance.setText(self.balance)

        self.get_data_dict()
        self.get_share_data_dict()

        # 显示学生身份标识使用情况
        self.ui.LEPK.setText(self.parent_address_list[0]['parent_address'])

    # 获取自己名下的所有教育存证数据，并存入data_dict
    def get_data_dict(self):
        total_time = 0
        cnt = 0
        parent_address = self.parent_address_list[0]
        while True:
            start_time = time.time()
            # 恢复第 next_index 个子地址
            next_index = parent_address['next_index']
            mnemonic_string = parent_address['mnemonic_string']
            child_account = mnemonic_to_child_account(mnemonic_string, next_index)
            # 第 next_index 个子地址的私钥和身份标识
            child_private_key = child_account['private_key']
            child_address = child_account['address']
            # 根据身份标识查询其对应的from_address、data_type、encrypt_string、hash
            res = self.LEContract.get_LE2(child_address)
            total_time += time.time() - start_time
            cnt += 1
            # 该身份标识没被用过
            if len(res) == 0:
                break
            for res_data in res:
                data = {
                    'from_address': res_data[0],
                    'data_type': res_data[1],
                    'encrypt_string': self.ipfs.download_text(res_data[2]),
                    'decrypt_dict': {},
                    'hash': res_data[3],
                }
                try:
                    # 尝试使用第 next_index 个子地址的私钥去解密
                    decrypt_dict = get_decrypt_dict(data['encrypt_string'], child_private_key)
                    # 插入解密后的数据
                    data['decrypt_dict'] = decrypt_dict
                    if data['from_address'] in self.trust_address_list:
                        verification_result = "true"
                    else:
                        verification_result = "false"
                    self.data_dict[data['data_type']][data['hash']] = {
                        'from_address': data['from_address'],
                        'data_type': data['data_type'],
                        'decrypt_dict': data['decrypt_dict'],
                        'hash': data['hash'],
                        'learn_sign': child_address,
                        'verification_result': verification_result,
                        'is_selected': False,
                    }
                except Exception as e:
                    logger.error(e)
            parent_address['next_index'] = next_index + 1
        logger.info(f"查询教育存证数据时间：{total_time}s，平均时间：{total_time/cnt}s, 共查询{cnt}次")

    # 获取自己名下的所有共享存证数据，并存入share_data_list
    def get_share_data_dict(self):
        parent_address = self.parent_address_list[1]
        while True:
            # 恢复第 next_index 个子地址
            next_index = parent_address['next_index']
            mnemonic_string = parent_address['mnemonic_string']
            child_account = mnemonic_to_child_account(mnemonic_string, next_index)
            # 第 next_index 个子地址的私钥和身份标识
            child_private_key = child_account['private_key']
            child_address = child_account['address']
            verification_code = child_private_key[:8]

            # 根据身份标识查询其对应的from_address、data_type、encrypt_string、hash
            res = self.SEContract.get_SE(child_address)
            # 该身份标识没被用过
            if len(res) == 0:
                break
            for res_data in res:
                data = {
                    'from_address': res_data[0],
                    'encrypt_hide_data_list': self.ipfs.download_text(res_data[1]).split(','),
                    'decrypt_hide_data_list': {},
                    'share_id': child_address,
                    'verification_code': verification_code,
                }
                try:
                    # if data['from_address'] != self.address:
                    #     continue
                    # 尝试使用第 next_index 个子地址的私钥去解密
                    decrypt_hide_data_list = get_decrypt_hide_data_list(data['encrypt_hide_data_list'], verification_code)
                    # 插入解密后的数据
                    data['decrypt_hide_data_list'] = decrypt_hide_data_list
                    self.share_data_list.append(data)
                except Exception as e:
                    logger.error(e)
            self.parent_address_list[1]['next_index'] = next_index + 1

    def get_next_child_account(self, mnemonic_string):
        index = self.index
        while True:
            child_account = mnemonic_to_child_account(mnemonic_string, index)
            child_address = child_account['address']
            if self.check_address_is_used(child_address) is False:
                self.index = index + 1
                return child_account
            index += 1
        # return mnemonic_to_child_account(mnemonic_string, 0)

    def check_address_is_used(self, child_address):
        res = self.LEContract.get_LE2(child_address)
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