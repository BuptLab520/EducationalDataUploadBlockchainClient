from PySide6.QtCore import Signal
from qfluentwidgets import NavigationInterface as FNavigationInterface, NavigationItemPosition, FluentIcon

from components.avatar_widget import AvatarWidget
from components.icon import MyIcon


class NavigationInterface(FNavigationInterface):
    index_changed = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent, True)
        self.__init_option()

    def __init_option(self):
        self.setExpandWidth(135)
        self.addItem(
            routeKey=self.parent().ui.stackedWidget.widget(0).objectName(),
            icon=FluentIcon.LABEL,
            # icon=MyIcon.UPLOAD_BLOCKCHAIN,
            text='上链',
            tooltip='上链',
            onClick=lambda: self.index_changed.emit(0),
        )
        # self.addItem(
        #     routeKey=self.parent().ui.stackedWidget.widget(1).objectName(),
        #     icon=MyIcon.UPLOAD_BLOCKCHAIN,
        #     text='上链',
        #     tooltip='上链',
        #     onClick=lambda: self.index_changed.emit(1)
        # )
        self.addItem(
            routeKey=self.parent().ui.stackedWidget.widget(2).objectName(),
            icon=FluentIcon.SEARCH,
            text='查询',
            tooltip='查询',
            onClick=lambda: self.index_changed.emit(2),
        )
        self.addItem(
            routeKey=self.parent().ui.stackedWidget.widget(3).objectName(),
            icon=FluentIcon.SHARE,
            text='共享',
            tooltip='共享',
            onClick=lambda: self.index_changed.emit(3),
        )
        self.addItem(
            routeKey=self.parent().ui.stackedWidget.widget(4).objectName(),
            icon=FluentIcon.COMPLETED,
            text='验证',
            tooltip='验证',
            onClick=lambda: self.index_changed.emit(4),
        )
        self.addItem(
            routeKey=self.parent().ui.stackedWidget.widget(5).objectName(),
            icon=FluentIcon.HOME,
            text='我的',
            tooltip='我的',
            onClick=lambda: self.index_changed.emit(5),
            position=NavigationItemPosition.BOTTOM
        )
        self.addItem(
            routeKey=self.parent().ui.stackedWidget.widget(6).objectName(),
            icon=FluentIcon.SETTING,
            text='设置',
            tooltip='设置',
            onClick=lambda: self.index_changed.emit(6),
            position=NavigationItemPosition.BOTTOM
        )
