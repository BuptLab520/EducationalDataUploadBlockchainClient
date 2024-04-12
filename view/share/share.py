from PySide6.QtGui import QColor
from PySide6.QtWidgets import QTableWidgetItem
from qframelesswindow import FramelessDialog
from PySide6.QtCore import Qt
from common.public import set_window_center, set_stylesheet
from view.share.ui_share import Ui_Dialog


class ShareWindow(FramelessDialog):

    def __init__(self, data_list, data_configuration_dict):
        super().__init__()

        self.data_list = data_list
        self.data_configuration_dict = data_configuration_dict

        self.stateTooltip = None
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        # self.setFixedSize(self.width(), self.height())
        set_window_center(self)
        self.titleBar.raise_()
        set_stylesheet(self, 'share')
        # 初始化
        self.init()
        # 组件绑定
        self.bind_event()

    def init(self):
        self.init_table_degree()
        self.init_table_course()
        self.init_table_contest()

    def bind_event(self):
        pass

    def init_table_degree(self):
        table = self.ui.TableWidgetDegree

        date_type = 'degree'

        # 设置表长宽和窗口长宽
        table.resize(self.data_configuration_dict[date_type]['size']['width'] - 150, 161)
        self.resize(self.data_configuration_dict[date_type]['size']['width'] - 110,
                    664)

        # 设置表的行列数量和列名
        row = len(self.data_list[date_type])
        column = 0
        verification_result = {
            'true': 0,
            'false': 0,
        }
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
        for i, data in enumerate(self.data_list[date_type]):
            verification_result[data['verification_result']] += 1
            for j, key in enumerate(header_label_list):
                item = QTableWidgetItem(data['decrypt_dict'][key])
                if data['verification_result'] == "true":
                    item.setBackground(QColor(208, 255, 208))
                else:
                    item.setBackground(QColor(255, 208, 208))
                table.setItem(i, j, item)
                table.item(i, j).setTextAlignment(Qt.AlignCenter)

        self.ui.SubtitleLabelDegree.setText("学位信息：（一共" + str(row) + "条学位信息，"
                                             "真实的" + str(verification_result['true']) + "条，"
                                             "虚假的" + str(verification_result['false']) + "条）")

    def init_table_course(self):
        table = self.ui.TableWidgetCourse

        date_type = 'course'

        # 设置表长宽和窗口长宽
        table.resize(self.data_configuration_dict[date_type]['size']['width'] - 150, 161)
        # self.resize(self.data_configuration_dict[date_type]['size']['width'],
        #             664)

        # 设置表的行列数量和列名
        row = len(self.data_list[date_type])
        column = 0
        verification_result = {
            'true': 0,
            'false': 0,
        }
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
        for i, data in enumerate(self.data_list[date_type]):
            verification_result[data['verification_result']] += 1
            for j, key in enumerate(header_label_list):
                item = QTableWidgetItem(data['decrypt_dict'][key])
                if data['verification_result'] == "true":
                    item.setBackground(QColor(208, 255, 208))
                else:
                    item.setBackground(QColor(255, 208, 208))
                table.setItem(i, j, item)
                table.item(i, j).setTextAlignment(Qt.AlignCenter)

        self.ui.SubtitleLabelCourse.setText("课程信息：（一共" + str(row) + "条课程信息，"
                                             "真实的" + str(verification_result['true']) + "条，"
                                             "虚假的" + str(verification_result['false']) + "条）")

    def init_table_contest(self):
        table = self.ui.TableWidgetContest
        date_type = 'contest'

        # 设置表长宽和窗口长宽
        table.resize(self.data_configuration_dict[date_type]['size']['width']-150, 161)
        # self.resize(self.data_configuration_dict[date_type]['size']['width'],
        #             664)

        # 设置表的行列数量和列名
        row = len(self.data_list[date_type])
        column = 0
        verification_result = {
            'true': 0,
            'false': 0,
        }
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
        for i, data in enumerate(self.data_list[date_type]):
            verification_result[data['verification_result']] += 1
            for j, key in enumerate(header_label_list):
                item = QTableWidgetItem(data['decrypt_dict'][key])
                if data['verification_result'] == "true":
                    item.setBackground(QColor(208, 255, 208))
                else:
                    item.setBackground(QColor(255, 208, 208))
                table.setItem(i, j, item)
                table.item(i, j).setTextAlignment(Qt.AlignCenter)

        self.ui.SubtitleLabelContest.setText("竞赛信息：（一共" + str(row) + "条竞赛信息，"
                                             "真实的" + str(verification_result['true']) + "条，"
                                             "虚假的" + str(verification_result['false']) + "条）")
