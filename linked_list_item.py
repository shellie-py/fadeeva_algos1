"""
Модуль для элементов списка LinkedList
"""

class LinkedListItem:
    """Узел двусвязного кольцевого списка"""

    def __init__(self, data=None):
        """
        Инициализация узла двусвязного списка.

        Args:
            data (Any, optional): Данные, хранящиеся в узле. По умолчанию None.
        """
        self._data = data
        self._next_item = None
        self._previous_item = None

    @property
    def data(self):
        """Данные, хранящиеся в узле"""
        return self._data

    @property
    def next_item(self):
        """Доступ к следующему элементу"""
        return self._next_item

    @next_item.setter
    def next_item(self, value):
        """Установка следующего элемента"""
        if not isinstance(value, LinkedListItem) and value is not None:
            raise TypeError("next_item должен быть LinkedListItem или None")
        self._next_item = value
        if value is not None and value.previous_item != self:
            value.previous_item = self

    @property
    def previous_item(self):
        """Доступ к предыдущему элементу"""
        return self._previous_item

    @previous_item.setter
    def previous_item(self, value):
        """Установка предыдущего элемента"""
        if not isinstance(value, LinkedListItem) and value is not None:
            raise TypeError("previous_item должен быть "
                            "LinkedListItem или None")
        self._previous_item = value
        if value is not None and value.next_item != self:
            value.next_item = self

    def __repr__(self):
        """Строковое представление для отладки"""
        return f"{repr(self._data)}"
