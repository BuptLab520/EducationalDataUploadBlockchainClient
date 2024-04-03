# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.5.3
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDateEdit, QHBoxLayout, QSizePolicy,
    QVBoxLayout, QWidget)

from qfluentwidgets import (ComboBox, LineEdit, PopUpAniStackedWidget, PushButton,
    StrongBodyLabel, TitleLabel)
import resource_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(873, 642)
        icon = QIcon()
        icon.addFile(u":/resource/images/logo.png", QSize(), QIcon.Normal, QIcon.Off)
        MainWindow.setWindowIcon(icon)
        self.main_layout = QHBoxLayout(MainWindow)
        self.main_layout.setSpacing(0)
        self.main_layout.setObjectName(u"main_layout")
        self.main_layout.setContentsMargins(0, 40, 0, 0)
        self.stackedWidget = PopUpAniStackedWidget(MainWindow)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.upload_blockchain_page = QWidget()
        self.upload_blockchain_page.setObjectName(u"upload_blockchain_page")
        self.upload_blockchain_page.setStyleSheet(u"")
        self.TitleLabel = TitleLabel(self.upload_blockchain_page)
        self.TitleLabel.setObjectName(u"TitleLabel")
        self.TitleLabel.setGeometry(QRect(10, 0, 174, 38))
        self.StrongBodyLabel_4 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_4.setObjectName(u"StrongBodyLabel_4")
        self.StrongBodyLabel_4.setGeometry(QRect(450, 80, 81, 33))
        self.StrongBodyLabel_5 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_5.setObjectName(u"StrongBodyLabel_5")
        self.StrongBodyLabel_5.setGeometry(QRect(450, 130, 81, 33))
        self.LineEdit_6 = LineEdit(self.upload_blockchain_page)
        self.LineEdit_6.setObjectName(u"LineEdit_6")
        self.LineEdit_6.setGeometry(QRect(220, 80, 211, 33))
        self.StrongBodyLabel_6 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_6.setObjectName(u"StrongBodyLabel_6")
        self.StrongBodyLabel_6.setGeometry(QRect(140, 80, 81, 33))
        self.LineEdit_7 = LineEdit(self.upload_blockchain_page)
        self.LineEdit_7.setObjectName(u"LineEdit_7")
        self.LineEdit_7.setGeometry(QRect(220, 130, 211, 33))
        self.StrongBodyLabel_7 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_7.setObjectName(u"StrongBodyLabel_7")
        self.StrongBodyLabel_7.setGeometry(QRect(140, 130, 81, 33))
        self.StrongBodyLabel_8 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_8.setObjectName(u"StrongBodyLabel_8")
        self.StrongBodyLabel_8.setGeometry(QRect(450, 180, 81, 33))
        self.StrongBodyLabel_9 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_9.setObjectName(u"StrongBodyLabel_9")
        self.StrongBodyLabel_9.setGeometry(QRect(140, 180, 81, 33))
        self.LineEdit_10 = LineEdit(self.upload_blockchain_page)
        self.LineEdit_10.setObjectName(u"LineEdit_10")
        self.LineEdit_10.setGeometry(QRect(220, 230, 211, 33))
        self.LineEdit_11 = LineEdit(self.upload_blockchain_page)
        self.LineEdit_11.setObjectName(u"LineEdit_11")
        self.LineEdit_11.setGeometry(QRect(530, 230, 211, 33))
        self.StrongBodyLabel_10 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_10.setObjectName(u"StrongBodyLabel_10")
        self.StrongBodyLabel_10.setGeometry(QRect(450, 230, 81, 33))
        self.StrongBodyLabel_11 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_11.setObjectName(u"StrongBodyLabel_11")
        self.StrongBodyLabel_11.setGeometry(QRect(140, 230, 81, 33))
        self.LineEdit_12 = LineEdit(self.upload_blockchain_page)
        self.LineEdit_12.setObjectName(u"LineEdit_12")
        self.LineEdit_12.setGeometry(QRect(220, 280, 211, 33))
        self.LineEdit_13 = LineEdit(self.upload_blockchain_page)
        self.LineEdit_13.setObjectName(u"LineEdit_13")
        self.LineEdit_13.setGeometry(QRect(530, 280, 211, 33))
        self.StrongBodyLabel_12 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_12.setObjectName(u"StrongBodyLabel_12")
        self.StrongBodyLabel_12.setGeometry(QRect(450, 280, 81, 33))
        self.StrongBodyLabel_13 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_13.setObjectName(u"StrongBodyLabel_13")
        self.StrongBodyLabel_13.setGeometry(QRect(140, 280, 81, 33))
        self.LineEdit_14 = LineEdit(self.upload_blockchain_page)
        self.LineEdit_14.setObjectName(u"LineEdit_14")
        self.LineEdit_14.setGeometry(QRect(220, 330, 211, 33))
        self.LineEdit_15 = LineEdit(self.upload_blockchain_page)
        self.LineEdit_15.setObjectName(u"LineEdit_15")
        self.LineEdit_15.setGeometry(QRect(530, 330, 211, 33))
        self.StrongBodyLabel_14 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_14.setObjectName(u"StrongBodyLabel_14")
        self.StrongBodyLabel_14.setGeometry(QRect(450, 330, 81, 33))
        self.StrongBodyLabel_15 = StrongBodyLabel(self.upload_blockchain_page)
        self.StrongBodyLabel_15.setObjectName(u"StrongBodyLabel_15")
        self.StrongBodyLabel_15.setGeometry(QRect(140, 330, 81, 33))
        self.PushButton = PushButton(self.upload_blockchain_page)
        self.PushButton.setObjectName(u"PushButton")
        self.PushButton.setGeometry(QRect(390, 390, 102, 32))
        self.dateEdit = QDateEdit(self.upload_blockchain_page)
        self.dateEdit.setObjectName(u"dateEdit")
        self.dateEdit.setGeometry(QRect(530, 80, 211, 33))
        self.dateEdit_2 = QDateEdit(self.upload_blockchain_page)
        self.dateEdit_2.setObjectName(u"dateEdit_2")
        self.dateEdit_2.setGeometry(QRect(530, 130, 211, 33))
        self.dateEdit_3 = QDateEdit(self.upload_blockchain_page)
        self.dateEdit_3.setObjectName(u"dateEdit_3")
        self.dateEdit_3.setGeometry(QRect(530, 180, 211, 33))
        self.ComboBox = ComboBox(self.upload_blockchain_page)
        self.ComboBox.setObjectName(u"ComboBox")
        self.ComboBox.setGeometry(QRect(220, 180, 211, 33))
        self.stackedWidget.addWidget(self.upload_blockchain_page)
        self.home_page = QWidget()
        self.home_page.setObjectName(u"home_page")
        self.home_page.setStyleSheet(u"")
        self.pushButton_2 = PushButton(self.home_page)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setGeometry(QRect(330, 240, 90, 30))
        self.stackedWidget.addWidget(self.home_page)
        self.setting_page = QWidget()
        self.setting_page.setObjectName(u"setting_page")
        self.horizontalLayout_2 = QHBoxLayout(self.setting_page)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.setting_layout = QVBoxLayout()
        self.setting_layout.setSpacing(0)
        self.setting_layout.setObjectName(u"setting_layout")

        self.horizontalLayout_2.addLayout(self.setting_layout)

        self.stackedWidget.addWidget(self.setting_page)

        self.main_layout.addWidget(self.stackedWidget)


        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u6559\u80b2\u6570\u636e\u4e0a\u94fe\u5ba2\u6237\u7aef", None))
        self.TitleLabel.setText(QCoreApplication.translate("MainWindow", u"\u6ce8\u518c\u5b66\u4f4d\u4fe1\u606f", None))
        self.StrongBodyLabel_4.setText(QCoreApplication.translate("MainWindow", u"\u5165\u5b66\u65f6\u95f4\uff1a", None))
        self.StrongBodyLabel_5.setText(QCoreApplication.translate("MainWindow", u"\u6bd5\u4e1a\u65f6\u95f4\uff1a", None))
        self.LineEdit_6.setText("")
        self.StrongBodyLabel_6.setText(QCoreApplication.translate("MainWindow", u"\u8eab\u4efd\u8bc1\uff1a", None))
        self.LineEdit_7.setText("")
        self.StrongBodyLabel_7.setText(QCoreApplication.translate("MainWindow", u"\u59d3\u540d\uff1a", None))
        self.StrongBodyLabel_8.setText(QCoreApplication.translate("MainWindow", u"\u9881\u53d1\u65f6\u95f4\uff1a", None))
        self.StrongBodyLabel_9.setText(QCoreApplication.translate("MainWindow", u"\u5b66\u4f4d\uff1a", None))
        self.LineEdit_10.setText("")
        self.LineEdit_11.setText("")
        self.StrongBodyLabel_10.setText(QCoreApplication.translate("MainWindow", u"\u8bc1\u4e66\u7f16\u53f7\uff1a", None))
        self.StrongBodyLabel_11.setText(QCoreApplication.translate("MainWindow", u"\u6bd5\u4e1a\u9662\u6821\uff1a", None))
        self.LineEdit_12.setText("")
        self.LineEdit_13.setText("")
        self.StrongBodyLabel_12.setText(QCoreApplication.translate("MainWindow", u"\u6821\u957f\u59d3\u540d\uff1a", None))
        self.StrongBodyLabel_13.setText(QCoreApplication.translate("MainWindow", u"\u5b66\u9662\uff1a", None))
        self.LineEdit_14.setText("")
        self.LineEdit_15.setText("")
        self.StrongBodyLabel_14.setText(QCoreApplication.translate("MainWindow", u"\u5b66\u751f\u516c\u94a5\uff1a", None))
        self.StrongBodyLabel_15.setText(QCoreApplication.translate("MainWindow", u"\u4e13\u4e1a\uff1a", None))
        self.PushButton.setText(QCoreApplication.translate("MainWindow", u"\u6ce8\u518c", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"page two", None))
    # retranslateUi

