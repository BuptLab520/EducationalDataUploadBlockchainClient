# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login_window.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFrame, QHBoxLayout,
    QLabel, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

from qfluentwidgets import (HyperlinkButton, LineEdit, PasswordLineEdit, PrimaryPushButton,
    PushButton, TitleLabel)
import resource_rc

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(362, 431)
        icon = QIcon()
        icon.addFile(u":/resource/images/logo.png", QSize(), QIcon.Normal, QIcon.Off)
        Dialog.setWindowIcon(icon)
        Dialog.setStyleSheet(u"")
        self.horizontalLayout = QHBoxLayout(Dialog)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(Dialog)
        self.frame.setObjectName(u"frame")
        self.frame.setStyleSheet(u"")
        self.frame.setFrameShape(QFrame.NoFrame)
        self.frame.setFrameShadow(QFrame.Raised)
        self.form = QFrame(self.frame)
        self.form.setObjectName(u"form")
        self.form.setGeometry(QRect(30, 60, 301, 321))
        self.form.setFrameShape(QFrame.NoFrame)
        self.form.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.form)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(20, 10, 20, 20)
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.TitleLabel = TitleLabel(self.form)
        self.TitleLabel.setObjectName(u"TitleLabel")

        self.verticalLayout_2.addWidget(self.TitleLabel)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.PasswordLineEdit = PasswordLineEdit(self.form)
        self.PasswordLineEdit.setObjectName(u"PasswordLineEdit")

        self.verticalLayout_2.addWidget(self.PasswordLineEdit)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_2)

        self.login = PrimaryPushButton(self.form)
        self.login.setObjectName(u"login")
        sizePolicy = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.login.sizePolicy().hasHeightForWidth())
        self.login.setSizePolicy(sizePolicy)
        self.login.setMinimumSize(QSize(0, 35))
        font = QFont()
        font.setFamilies([u"Microsoft YaHei"])
        self.login.setFont(font)

        self.verticalLayout_2.addWidget(self.login)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_3)

        self.forgetPassword = HyperlinkButton(self.form)
        self.forgetPassword.setObjectName(u"forgetPassword")

        self.verticalLayout_2.addWidget(self.forgetPassword)


        self.horizontalLayout_8.addLayout(self.verticalLayout_2)

        self.copyright = QLabel(self.frame)
        self.copyright.setObjectName(u"copyright")
        self.copyright.setGeometry(QRect(70, 380, 220, 31))
        font1 = QFont()
        font1.setFamilies([u"Arial"])
        font1.setPointSize(10)
        self.copyright.setFont(font1)
        self.copyright.setAlignment(Qt.AlignCenter)

        self.horizontalLayout.addWidget(self.frame)


        self.retranslateUi(Dialog)

        self.login.setDefault(True)


        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"\u767b\u5f55\u7cfb\u7edf", None))
        self.TitleLabel.setText(QCoreApplication.translate("Dialog", u"\u6559\u80b2\u6570\u636e\u4e0a\u94fe\u5ba2\u6237\u7aef", None))
        self.login.setText(QCoreApplication.translate("Dialog", u"\u767b\u9646", None))
        self.forgetPassword.setText(QCoreApplication.translate("Dialog", u"\u5fd8\u8bb0\u5bc6\u7801", None))
        self.copyright.setText(QCoreApplication.translate("Dialog", u"\u00a9Copyright \u5728\u914d\u7f6e\u6587\u4ef6\u4fee\u6539", None))
    # retranslateUi

