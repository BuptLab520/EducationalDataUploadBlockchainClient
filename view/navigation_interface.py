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
        self.setExpandWidth(160)
        self.addItem(
            routeKey=self.parent().ui.stackedWidget.widget(0).objectName(),
            icon=f':/resource/images/icons/degree_white.svg',
            text='教育数据上链',
            tooltip='教育数据上链',
            onClick=lambda: self.index_changed.emit(0)
        )
        self.addItem(
            routeKey=self.parent().ui.stackedWidget.widget(1).objectName(),
            # icon=f':/resource/images/icons/click_white.svg',
            icon=FluentIcon.HOME_FILL,
            text='我的',
            tooltip='我的',
            onClick=lambda: self.index_changed.emit(1),
            position=NavigationItemPosition.BOTTOM
        )
        self.addItem(
            routeKey=self.parent().ui.stackedWidget.widget(2).objectName(),
            icon=FluentIcon.SETTING,
            text='设置',
            tooltip='设置',
            onClick=lambda: self.index_changed.emit(2),
            position=NavigationItemPosition.BOTTOM
        )
