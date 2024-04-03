# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'create_wallet.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QLabel,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

from qfluentwidgets import (BodyLabel, HyperlinkLabel, LineEdit, PasswordLineEdit,
    PushButton, TextEdit, TitleLabel)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(732, 649)
        self.BodyLabel = BodyLabel(Dialog)
        self.BodyLabel.setObjectName(u"BodyLabel")
        self.BodyLabel.setGeometry(QRect(30, 230, 81, 19))
        self.verticalLayoutWidget = QWidget(Dialog)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(30, 270, 671, 261))
        self.verticalLayout_1 = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout_1.setObjectName(u"verticalLayout_1")
        self.verticalLayout_1.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_1 = QHBoxLayout()
        self.horizontalLayout_1.setObjectName(u"horizontalLayout_1")
        self.label_1 = QLabel(self.verticalLayoutWidget)
        self.label_1.setObjectName(u"label_1")

        self.horizontalLayout_1.addWidget(self.label_1)

        self.PasswordLineEdit_1 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_1.setObjectName(u"PasswordLineEdit_1")

        self.horizontalLayout_1.addWidget(self.PasswordLineEdit_1)

        self.horizontalSpacer_9 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_1.addItem(self.horizontalSpacer_9)

        self.label_2 = QLabel(self.verticalLayoutWidget)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_1.addWidget(self.label_2)

        self.PasswordLineEdit_2 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_2.setObjectName(u"PasswordLineEdit_2")

        self.horizontalLayout_1.addWidget(self.PasswordLineEdit_2)

        self.horizontalSpacer_10 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_1.addItem(self.horizontalSpacer_10)

        self.label_3 = QLabel(self.verticalLayoutWidget)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_1.addWidget(self.label_3)

        self.PasswordLineEdit_3 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_3.setObjectName(u"PasswordLineEdit_3")

        self.horizontalLayout_1.addWidget(self.PasswordLineEdit_3)


        self.verticalLayout_1.addLayout(self.horizontalLayout_1)

        self.verticalSpacer_1 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_1.addItem(self.verticalSpacer_1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_4 = QLabel(self.verticalLayoutWidget)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_2.addWidget(self.label_4)

        self.PasswordLineEdit_4 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_4.setObjectName(u"PasswordLineEdit_4")

        self.horizontalLayout_2.addWidget(self.PasswordLineEdit_4)

        self.horizontalSpacer_11 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_11)

        self.label_5 = QLabel(self.verticalLayoutWidget)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_2.addWidget(self.label_5)

        self.PasswordLineEdit_5 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_5.setObjectName(u"PasswordLineEdit_5")

        self.horizontalLayout_2.addWidget(self.PasswordLineEdit_5)

        self.horizontalSpacer_12 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_12)

        self.label_6 = QLabel(self.verticalLayoutWidget)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout_2.addWidget(self.label_6)

        self.PasswordLineEdit_6 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_6.setObjectName(u"PasswordLineEdit_6")

        self.horizontalLayout_2.addWidget(self.PasswordLineEdit_6)


        self.verticalLayout_1.addLayout(self.horizontalLayout_2)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_1.addItem(self.verticalSpacer_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_7 = QLabel(self.verticalLayoutWidget)
        self.label_7.setObjectName(u"label_7")

        self.horizontalLayout_3.addWidget(self.label_7)

        self.PasswordLineEdit_7 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_7.setObjectName(u"PasswordLineEdit_7")

        self.horizontalLayout_3.addWidget(self.PasswordLineEdit_7)

        self.horizontalSpacer_13 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_13)

        self.label_8 = QLabel(self.verticalLayoutWidget)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_3.addWidget(self.label_8)

        self.PasswordLineEdit_8 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_8.setObjectName(u"PasswordLineEdit_8")

        self.horizontalLayout_3.addWidget(self.PasswordLineEdit_8)

        self.horizontalSpacer_14 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_14)

        self.label_9 = QLabel(self.verticalLayoutWidget)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_3.addWidget(self.label_9)

        self.PasswordLineEdit_9 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_9.setObjectName(u"PasswordLineEdit_9")

        self.horizontalLayout_3.addWidget(self.PasswordLineEdit_9)


        self.verticalLayout_1.addLayout(self.horizontalLayout_3)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_1.addItem(self.verticalSpacer_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_10 = QLabel(self.verticalLayoutWidget)
        self.label_10.setObjectName(u"label_10")

        self.horizontalLayout_4.addWidget(self.label_10)

        self.PasswordLineEdit_10 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_10.setObjectName(u"PasswordLineEdit_10")

        self.horizontalLayout_4.addWidget(self.PasswordLineEdit_10)

        self.horizontalSpacer_15 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_15)

        self.label_11 = QLabel(self.verticalLayoutWidget)
        self.label_11.setObjectName(u"label_11")

        self.horizontalLayout_4.addWidget(self.label_11)

        self.PasswordLineEdit_11 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_11.setObjectName(u"PasswordLineEdit_11")

        self.horizontalLayout_4.addWidget(self.PasswordLineEdit_11)

        self.horizontalSpacer_16 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_16)

        self.label_12 = QLabel(self.verticalLayoutWidget)
        self.label_12.setObjectName(u"label_12")

        self.horizontalLayout_4.addWidget(self.label_12)

        self.PasswordLineEdit_12 = PasswordLineEdit(self.verticalLayoutWidget)
        self.PasswordLineEdit_12.setObjectName(u"PasswordLineEdit_12")

        self.horizontalLayout_4.addWidget(self.PasswordLineEdit_12)


        self.verticalLayout_1.addLayout(self.horizontalLayout_4)

        self.TitleLabel = TitleLabel(Dialog)
        self.TitleLabel.setObjectName(u"TitleLabel")
        self.TitleLabel.setGeometry(QRect(240, 10, 261, 38))
        self.TextEdit = TextEdit(Dialog)
        self.TextEdit.setObjectName(u"TextEdit")
        self.TextEdit.setGeometry(QRect(100, 60, 531, 161))
        self.PushButton = PushButton(Dialog)
        self.PushButton.setObjectName(u"PushButton")
        self.PushButton.setGeometry(QRect(310, 600, 102, 32))
        self.HyperlinkLabel_1 = HyperlinkLabel(Dialog)
        self.HyperlinkLabel_1.setObjectName(u"HyperlinkLabel_1")
        self.HyperlinkLabel_1.setGeometry(QRect(80, 560, 71, 19))
        self.HyperlinkLabel_2 = HyperlinkLabel(Dialog)
        self.HyperlinkLabel_2.setObjectName(u"HyperlinkLabel_2")
        self.HyperlinkLabel_2.setGeometry(QRect(570, 560, 91, 19))

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"\u521b\u5efa\u8d26\u6237", None))
        self.BodyLabel.setText(QCoreApplication.translate("Dialog", u"\u79c1\u94a5\u52a9\u8bb0\u8bcd", None))
        self.label_1.setText(QCoreApplication.translate("Dialog", u"1.", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"2.", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"3.", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"4.", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"5.", None))
        self.label_6.setText(QCoreApplication.translate("Dialog", u"6.", None))
        self.label_7.setText(QCoreApplication.translate("Dialog", u"7.", None))
        self.label_8.setText(QCoreApplication.translate("Dialog", u"8.", None))
        self.label_9.setText(QCoreApplication.translate("Dialog", u"9.", None))
        self.label_10.setText(QCoreApplication.translate("Dialog", u"10.", None))
        self.label_11.setText(QCoreApplication.translate("Dialog", u"11.", None))
        self.label_12.setText(QCoreApplication.translate("Dialog", u"12.", None))
        self.TitleLabel.setText(QCoreApplication.translate("Dialog", u"\u5199\u4e0b\u60a8\u7684\u79c1\u94a5\u52a9\u8bb0\u8bcd", None))
        self.TextEdit.setHtml(QCoreApplication.translate("Dialog", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:'Segoe UI','Microsoft YaHei','PingFang SC','SimSun'; font-size:14px; font-weight:400; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:14pt;\">\u8bf7\u5199\u4e0b\u8fd9\u4e2a\u753112\u4e2a\u5355\u8bcd\u7ec4\u6210\u7684\u8d26\u6237\u79c1\u94a5\u52a9\u8bb0\u8bcd\uff0c\u7136\u540e\u5c06\u5176\u4fdd\u5b58\u5230\u60a8\u4fe1\u4efb\u5e76\u4e14\u53ea\u6709\u60a8\u53ef\u4ee5\u8bbf\u95ee\u7684\u5730\u65b9\u3002</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:14pt; font-weight:600;\">\u63d0\u793a:</span></p>\n"
"<"
                        "p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt;\">1.\u4fdd\u5b58\u5230\u5bc6\u7801\u7ba1\u7406\u5de5\u5177\u3002</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt;\">2.\u5b89\u5168\u5b58\u653e\u5728\u4fdd\u9669\u7bb1\u5185\u3002</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt;\">3.\u5199\u4e0b\u5e76\u5b58\u50a8\u5728\u591a\u4e2a\u79d8\u5bc6\u4f4d\u7f6e\u3002</span></p></body></html>", None))
        self.PushButton.setText(QCoreApplication.translate("Dialog", u"\u4e0b\u4e00\u6b65", None))
        self.HyperlinkLabel_1.setText(QCoreApplication.translate("Dialog", u"\u663e\u793a\u52a9\u8bb0\u8bcd", None))
        self.HyperlinkLabel_2.setText(QCoreApplication.translate("Dialog", u"\u590d\u5236\u5230\u526a\u5207\u677f", None))
    # retranslateUi

