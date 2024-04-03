# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'welcome.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

from qfluentwidgets import (CheckBox, PushButton, TitleLabel)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(333, 283)
        self.verticalLayoutWidget = QWidget(Dialog)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(30, 30, 271, 221))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.TitleLabel = TitleLabel(self.verticalLayoutWidget)
        self.TitleLabel.setObjectName(u"TitleLabel")

        self.verticalLayout.addWidget(self.TitleLabel)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_3)

        self.CheckBox_1 = CheckBox(self.verticalLayoutWidget)
        self.CheckBox_1.setObjectName(u"CheckBox_1")

        self.verticalLayout.addWidget(self.CheckBox_1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.PushButton_1 = PushButton(self.verticalLayoutWidget)
        self.PushButton_1.setObjectName(u"PushButton_1")

        self.verticalLayout.addWidget(self.PushButton_1)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_2)

        self.PushButton_2 = PushButton(self.verticalLayoutWidget)
        self.PushButton_2.setObjectName(u"PushButton_2")

        self.verticalLayout.addWidget(self.PushButton_2)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Welcome", None))
        self.TitleLabel.setText(QCoreApplication.translate("Dialog", u"\u6559\u80b2\u6570\u636e\u4e0a\u94fe\u5ba2\u6237\u7aef", None))
        self.CheckBox_1.setText(QCoreApplication.translate("Dialog", u"\u6211\u540c\u610f\u6559\u80b2\u6570\u636e\u4e0a\u94fe\u5ba2\u6237\u7aef\u7684\u4f7f\u7528\u6761\u6b3e", None))
        self.PushButton_1.setText(QCoreApplication.translate("Dialog", u"\u521b\u5efa\u65b0\u94b1\u5305", None))
        self.PushButton_2.setText(QCoreApplication.translate("Dialog", u"\u5bfc\u5165\u73b0\u6709\u94b1\u5305", None))
    # retranslateUi

