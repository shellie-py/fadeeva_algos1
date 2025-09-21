"""
Модуль, реализующий работу двусвязного кольцевого списка
"""
from linked_list_item import LinkedListItem


class LinkedList:
    """Двусвязный кольцевой список"""

    def __init__(self, first_item=None):
        """
            Инициализация кольцевого двусвязного списка.

            Args:
                first_item (LinkedListItem, optional): Первый элемент списка
        """
        self._first_item = first_item
        self._tail = None
        self.size = 0
        self._current_iter = None
        self._iter_count = 0

        if self.first_item is not None:
            self._compute_tail_and_size()

    def _compute_tail_and_size(self):
        """Вычисление хвоста и размера списка,
         Создание кольцевого списка"""
        if self.first_item is None:
            return

        current = self.first_item
        count = 1

        while (current.next_item is not None and
               current.next_item != self.first_item):
            current = current.next_item
            count += 1

        self._tail = current
        self.size = count

        if self._tail is not None and self.first_item is not None:
            self._tail.next_item = self.first_item
            self.first_item.previous_item = self._tail

    @property
    def first_item(self):
        """Первый элемент списка"""
        return self._first_item

    @property
    def last(self):
        """Получение последнего элемента списка"""
        return self._tail

    def append_left(self, item):
        """Добавление элемента в начало списка"""
        new_item = LinkedListItem(item)

        if self.first_item is None:
            self._first_item = new_item
            self._tail = new_item
            new_item.next_item = new_item
            new_item.previous_item = new_item
        else:
            new_item.next_item = self.first_item
            new_item.previous_item = self._tail
            self.first_item.previous_item = new_item
            self._tail.next_item = new_item
            self._first_item = new_item

        self.size += 1

    def append_right(self, item):
        """Добавление элемента в конец списка"""
        new_item = LinkedListItem(item)

        if self.first_item is None:
            self._first_item = new_item
            self._tail = new_item
            new_item.next_item = new_item
            new_item.previous_item = new_item
        else:
            new_item.next_item = self.first_item
            new_item.previous_item = self._tail
            self._tail.next_item = new_item
            self.first_item.previous_item = new_item
            self._tail = new_item

        self.size += 1

    def append(self, item):
        """Алиас для append_right"""
        self.append_right(item)

    def remove(self, item):
        """Удаление элемента"""
        if self.first_item is None:
            raise ValueError("Невозможно удалить элемент"
                             "из пустого списка")

        # Используем итератор вместо несуществующего items()
        for node in self:
            if node.data == item:
                if self.size == 1:
                    self._first_item = None
                    self._tail = None
                else:
                    node.previous_item.next_item = node.next_item
                    node.next_item.previous_item = node.previous_item

                    if node == self.first_item:
                        self._first_item = node.next_item
                        if self.size == 2:
                            self._tail = self._first_item
                    if node == self._tail:
                        self._tail = node.previous_item
                        if self.size == 2:
                            self._first_item = self._tail

                    # Обновляем кольцевые связи
                    if self._first_item is not None:
                        self._tail.next_item = self._first_item
                        self._first_item.previous_item = self._tail

                self.size -= 1
                return

        raise ValueError("Элемент не найден в списке")

    def insert(self, previous, item):
        """Вставка элемента после указанного элемента"""
        if self.first_item is None:
            raise ValueError("Нельзя вставить элемент в пустой список")

        current = self.first_item
        for _ in range(self.size):
            if current.data == previous:
                new_item = LinkedListItem(item)

                original_next = current.next_item

                new_item.next_item = original_next
                new_item.previous_item = current

                current.next_item = new_item
                original_next.previous_item = new_item

                if current == self._tail:
                    self._tail = new_item

                # Обновляем кольцевые связи
                if self._tail.next_item != self.first_item:
                    self._tail.next_item = self.first_item
                if self.first_item.previous_item != self._tail:
                    self.first_item.previous_item = self._tail

                self.size += 1
                return

            current = current.next_item

        raise ValueError("Предыдущий элемент не найден в списке")

    def __len__(self):
        """Длина списка"""
        return self.size

    def __iter__(self):
        """Возвращает итератор (сам объект)"""
        self._current_iter = self.first_item
        self._iter_count = 0
        return self

    def __next__(self):
        """Возвращает следующий элемент данных"""
        if (self.first_item is None or
                self._iter_count >= self.size or
                self._current_iter is None):
            raise StopIteration

        # Возвращаем объект LinkedListItem, а не data
        node = self._current_iter
        self._current_iter = self._current_iter.next_item
        self._iter_count += 1
        return node

    def __getitem__(self, index):
        """Получение элемента по индексу"""
        if self._first_item is None:
            raise IndexError("List index out of range")

        length = len(self)
        if index < 0:
            index = length + index

        if index < 0 or index >= length:
            raise IndexError("List index out of range")

        current = self._first_item
        for _ in range(index):
            current = current.next_item

        return current.data

    def __contains__(self, item):
        """Проверка наличия элемента в списке"""
        if self._first_item is None:
            return False

        current = self._first_item
        while True:
            if current.data == item:
                return True

            current = current.next_item
            if current == self._first_item:
                break

        return False

    def __reversed__(self):
        """Обратный итератор по данным"""
        if self.first_item is None:
            return

        current = self._tail
        for _ in range(self.size):
            yield current.data
            current = current.previous_item
