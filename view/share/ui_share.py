# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'share.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QHeaderView, QLabel,
    QSizePolicy, QTableWidget, QTableWidgetItem, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(735, 611)
        self.TableWidgetDegree = QTableWidget(Dialog)
        self.TableWidgetDegree.setObjectName(u"TableWidgetDegree")
        self.TableWidgetDegree.setGeometry(QRect(20, 50, 691, 121))
        self.TableWidgetCourse = QTableWidget(Dialog)
        self.TableWidgetCourse.setObjectName(u"TableWidgetCourse")
        self.TableWidgetCourse.setGeometry(QRect(20, 250, 691, 121))
        self.TableWidgetContest = QTableWidget(Dialog)
        self.TableWidgetContest.setObjectName(u"TableWidgetContest")
        self.TableWidgetContest.setGeometry(QRect(20, 450, 691, 121))
        self.SubtitleLabelDegree = QLabel(Dialog)
        self.SubtitleLabelDegree.setObjectName(u"SubtitleLabelDegree")
        self.SubtitleLabelDegree.setGeometry(QRect(20, 20, 691, 16))
        self.SubtitleLabelCourse = QLabel(Dialog)
        self.SubtitleLabelCourse.setObjectName(u"SubtitleLabelCourse")
        self.SubtitleLabelCourse.setGeometry(QRect(20, 220, 691, 16))
        self.SubtitleLabelContest = QLabel(Dialog)
        self.SubtitleLabelContest.setObjectName(u"SubtitleLabelContest")
        self.SubtitleLabelContest.setGeometry(QRect(20, 420, 691, 16))

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.SubtitleLabelDegree.setText(QCoreApplication.translate("Dialog", u"\u5b66\u4f4d\u4fe1\u606f", None))
        self.SubtitleLabelCourse.setText(QCoreApplication.translate("Dialog", u"\u8bfe\u7a0b\u4fe1\u606f", None))
        self.SubtitleLabelContest.setText(QCoreApplication.translate("Dialog", u"\u7ade\u8d5b\u4fe1\u606f", None))
    # retranslateUi

