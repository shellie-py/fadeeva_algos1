"""
Модуль, реализующий логику работы плейлиста
"""
import threading
import pygame
from linked_list import LinkedList


class PlayList(LinkedList):
    """Класс плейлиста на основе двусвязного кольцевого списка"""

    def __init__(self):
        super().__init__()
        self.play_mode = None
        self._current = None
        self.is_playing = False
        self.play_thread = None

    def add_track(self, track):
        """Добавление трека в плейлист"""
        self.append(track)

    def remove_track(self, track):
        """Удаление трека из плейлиста"""
        if self._current and self._current.data == track:
            self.stop()
        self.remove(track)

    def move_track(self, track, target_position):
        """Перемещение трека на указанную позицию"""
        if target_position < 0 or target_position > self.size:
            raise ValueError("Неверная позиция")

        self.remove(track)

        if target_position == 0:
            self.append_left(track)
        else:
            current = self.first_item
            for _ in range(target_position - 1):
                current = current.next_item
            self.insert(current.data, track)

    def play_all(self, start_track=None):
        """Начать проигрывать все треки, начиная с указанного"""
        if not self.size:
            raise ValueError("Плейлист пуст")

        if start_track:
            current = self.first_item
            found = False
            while True:
                if current.data == start_track:
                    self._current = current
                    found = True
                    break
                current = current.next_item
                if current == self.first_item:
                    break
            if not found:
                raise ValueError("Трек не найден в плейлисте")
        else:
            self._current = self.first_item

        self.is_playing = True
        self._play_next_in_thread()

    def play_single(self, track):
        """Воспроизвести один трек"""
        if not self.size:
            raise ValueError("Плейлист пуст")

        # Найти трек
        current = self.first_item
        found = False
        while True:
            if current.data == track:
                self._current = current
                found = True
                break
            current = current.next_item
            if current == self.first_item:
                break

        if not found:
            raise ValueError("Трек не найден в плейлисте")

        self.is_playing = False
        self._play_current()

    def next_track(self):
        """Перейти к следующему треку"""
        if self._current is not None:
            self._current = self._current.next_item
            self._play_current()

    def previous_track(self):
        """Перейти к предыдущему треку"""
        if self._current is not None:
            self._current = self._current.previous_item
            self._play_current()

    def _play_current(self):
        """Воспроизвести текущий трек"""
        if self._current is not None:
            track = self._current.data
            try:
                pygame.mixer.music.load(track.file_path)
                pygame.mixer.music.play()
            except Exception as e:
                print(f"Ошибка воспроизведения {track.name}: {e}")

    def _play_next_in_thread(self):
        """Воспроизведение следующего трека в отдельном потоке"""
        if not self.is_playing or self._current is None:
            return

        def play_loop():
            while self.is_playing:
                self._play_current()
                while pygame.mixer.music.get_busy() and self.is_playing:
                    pygame.time.wait(100)

                if self.is_playing:
                    self._current = self._current.next_item
                    if self._current == self.first_item:
                        pass

                pygame.time.wait(500)

        if self.play_thread is None or not self.play_thread.is_alive():
            self.play_thread = threading.Thread(target=play_loop, daemon=True)
            self.play_thread.start()

    def stop(self):
        """Остановить воспроизведение"""
        self.is_playing = False
        pygame.mixer.music.stop()

    @staticmethod
    def pause():
        """Пауза воспроизведения"""
        pygame.mixer.music.pause()

    @staticmethod
    def unpause():
        """Возобновить воспроизведение"""
        pygame.mixer.music.unpause()

    @property
    def current(self):
        """Получить текущий трек"""
        return self._current.data if self._current else None

    def clear(self):
        """Очистить плейлист"""
        self.stop()
        self._first_item = None
        self._tail = None
        self.size = 0
        self._current = None

    def get_track_at_position(self, position):
        """Получить трек по позиции"""
        if position < 0 or position >= self.size:
            return None
        current = self.first_item
        for _ in range(position):
            current = current.next_item
        return current.data
