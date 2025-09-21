"""
Модуль графического интерфейса музыкального плеера.
Реализует основной интерфейс приложения с поддержкой нескольких плейлистов.
"""

import tkinter as tk
from tkinter import messagebox, Listbox, END, filedialog, simpledialog
from pathlib import Path
import pygame
from play_list import PlayList
from composition import Composition
from linked_list import LinkedList


class MusicPlayerApp:
    """Графический интерфейс музыкального плеера"""

    def __init__(self, root):
        """
        Инициализация музыкального плеера
        """
        self.root = root
        self.root.title("Музыкальный Плеер")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f8f9ff')

        # Инициализация pygame mixer
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)

        # Основные структуры данных
        self.library = LinkedList()
        self.playlists = {}
        self.current_playlist_name = None
        self.selected_tracks = []

        # UI элементы (инициализируем как None)
        self.playlist_listbox = None
        self.library_listbox = None
        self.active_playlist_listbox = None
        self.current_playlist_label = None
        self.current_label = None
        self.status_label = None

        self.setup_ui()

    def setup_ui(self):
        """Настройка пользовательского интерфейса"""
        # Главный контейнер
        main_container = tk.Frame(self.root, bg='white')
        main_container.place(relwidth=1, relheight=1, x=10, y=10)

        # Заголовок
        self._create_header(main_container)

        # Основной контент
        self._create_content(main_container)

        # Привязка событий
        self._bind_events()

        # Инициализация первого плейлиста
        self.create_new_playlist()

    @staticmethod
    def _create_header(parent):
        """Создание заголовка приложения"""
        header_frame = tk.Frame(parent, bg='#e3f2fd', height=50)
        header_frame.pack(fill=tk.X, padx=10, pady=(10, 5))
        header_frame.pack_propagate(False)

        title_label = tk.Label(header_frame, text="Музыкальный Плеер",
                               font=("Comic Sans", 18, "bold"),
                               bg='#e3f2fd', fg='#1976d2')
        title_label.pack(expand=True)

    def _create_content(self, parent):
        """Создание основного контента"""
        content_frame = tk.Frame(parent, bg='white')
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # Левая панель
        self._create_left_panel(content_frame)

        # Правая панель
        self._create_right_panel(content_frame)

    def _create_left_panel(self, parent):
        """Создание левой панели с списками"""
        left_panel = tk.Frame(parent, bg='white', width=650)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # Список плейлистов
        self._create_playlists_section(left_panel)

        # Библиотека треков
        self._create_library_section(left_panel)

        # Активный плейлист
        self._create_active_playlist_section(left_panel)

    def _create_playlists_section(self, parent):
        """Создание секции списка плейлистов"""
        playlists_title = tk.Label(parent, text="📂 Мои плейлисты",
                                   font=("Comic Sans", 14, "bold"),
                                   bg='white', fg='#1976d2')
        playlists_title.pack(anchor=tk.W, padx=5, pady=(0, 5))

        self.playlist_listbox = Listbox(parent, font=("Comic Sans", 10),
                                        selectmode=tk.SINGLE,
                                        bg='white', fg='black',
                                        relief='flat', bd=0,
                                        highlightthickness=0,
                                        selectbackground='#bbdefb',
                                        selectforeground='black',
                                        height=6)
        self.playlist_listbox.pack(fill=tk.X, padx=5, pady=(0, 10))

        playlist_scrollbar = tk.Scrollbar(parent, orient=tk.VERTICAL,
                                          command=self.playlist_listbox.yview,
                                          bg='white', troughcolor='#e3f2fd',
                                          relief='flat', bd=0)
        playlist_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.playlist_listbox.config(yscrollcommand=playlist_scrollbar.set)

    def _create_library_section(self, parent):
        """Создание секции библиотеки треков"""
        lib_title = tk.Label(parent, text="📚 Библиотека треков",
                             font=("Comic Sans", 14, "bold"),
                             bg='white', fg='#1976d2')
        lib_title.pack(anchor=tk.W, padx=5, pady=(0, 5))

        self.library_listbox = Listbox(parent, font=("Comic Sans", 10),
                                       selectmode=tk.MULTIPLE,
                                       bg='white', fg='black',
                                       relief='flat', bd=0,
                                       highlightthickness=0,
                                       selectbackground='#bbdefb',
                                       selectforeground='black')
        self.library_listbox.pack(fill=tk.BOTH,
                                  expand=True, padx=5, pady=(0, 10))

        lib_scrollbar = tk.Scrollbar(parent, orient=tk.VERTICAL,
                                     command=self.library_listbox.yview,
                                     bg='white', troughcolor='#e3f2fd',
                                     relief='flat', bd=0)
        lib_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.library_listbox.config(yscrollcommand=lib_scrollbar.set)

    def _create_active_playlist_section(self, parent):
        """Создание секции активного плейлиста"""
        active_playlist_title = tk.Label(parent, text="🎵 Активный плейлист",
                                         font=("Comic Sans", 14, "bold"),
                                         bg='white', fg='#1976d2')
        active_playlist_title.pack(anchor=tk.W, padx=5, pady=(0, 5))

        self.active_playlist_listbox = Listbox(parent, font=("Comic Sans", 10),
                                               selectmode=tk.SINGLE,
                                               bg='white', fg='black',
                                               relief='flat', bd=0,
                                               highlightthickness=0,
                                               selectbackground='#bbdefb',
                                               selectforeground='black')
        self.active_playlist_listbox.pack(fill=tk.BOTH,
                                      expand=True, padx=5, pady=(0, 0))

        active_scrollbar = tk.Scrollbar(parent, orient=tk.VERTICAL,
                                command=self.active_playlist_listbox.yview,
                                bg='white', troughcolor='#e3f2fd',
                                relief='flat', bd=0)
        active_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        (self.active_playlist_listbox.config
         (yscrollcommand=active_scrollbar.set))

    def _create_right_panel(self, parent):
        """Создание правой панели с кнопками"""
        right_panel = tk.Frame(parent, bg='white', width=300)
        right_panel.pack(side=tk.RIGHT, fill=tk.Y)

        # Секция плейлистов
        self._create_playlists_buttons(right_panel)

        # Секция библиотеки
        self._create_library_buttons(right_panel)

        # Секция активного плейлиста
        self._create_active_playlist_buttons(right_panel)

        # Секция управления воспроизведением
        self._create_control_buttons(right_panel)

        # Секция навигации
        self._create_navigation_buttons(right_panel)

        # Информационная панель
        self._create_info_panel(right_panel)

    def _create_playlists_buttons(self, parent):
        """Создание кнопок управления плейлистами"""
        title = tk.Label(parent, text="📂 Плейлисты",
                         font=("Comic Sans", 10, "bold"),
                         bg='white', fg='#1976d2')
        title.pack(anchor=tk.W, padx=5, pady=(0, 5))

        tk.Button(parent, text="➕ Новый плейлист",
                  command=self.create_new_playlist,
                  bg='#c8e6c9', fg='#388e3c',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

        tk.Button(parent, text="🗑️ Удалить плейлист",
                  command=self.delete_playlist,
                  bg='#ffcdd2', fg='#d32f2f',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

    def _create_library_buttons(self, parent):
        """Создание кнопок библиотеки"""
        tk.Button(parent, text="📁 Добавить папку",
                  command=self.add_folder,
                  bg='#bbdefb', fg='#1976d2',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X,
                                      padx=5, pady=(10, 2))

        tk.Button(parent, text="➕ Добавить файлы",
                  command=self.add_files,
                  bg='#bbdefb', fg='#1976d2',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

    def _create_active_playlist_buttons(self, parent):
        """Создание кнопок активного плейлиста"""
        title = tk.Label(parent, text="🎵 Активный плейлист",
                         font=("Comic Sans", 10, "bold"),
                         bg='white', fg='#1976d2')
        title.pack(anchor=tk.W, padx=5, pady=(10, 5))

        tk.Button(parent, text="➕ В плейлист",
                  command=self.add_to_current_playlist,
                  bg='#c8e6c9', fg='#388e3c',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

        tk.Button(parent, text="🗑️ Удалить трек",
                  command=self.remove_from_playlist,
                  bg='#ffcdd2', fg='#d32f2f',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

        tk.Button(parent, text="🔄 Переместить",
                  command=self.move_track_dialog,
                  bg='#fff9c4', fg='#f57c00',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

    def _create_control_buttons(self, parent):
        """Создание кнопок управления воспроизведением"""
        title = tk.Label(parent, text="🎛️ Управление",
                         font=("Comic Sans", 10, "bold"),
                         bg='white', fg='#1976d2')
        title.pack(anchor=tk.W, padx=5, pady=(10, 5))

        tk.Button(parent, text="⏹️ Стоп",
                  command=self.stop,
                  bg='#ffcdd2', fg='#d32f2f',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

        tk.Button(parent, text="⏸️ Пауза",
                  command=self.pause,
                  bg='#fff9c4', fg='#f57c00',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

        tk.Button(parent, text="▶️ Воспроизвести",
                  command=self.play_current,
                  bg='#c8e6c9', fg='#388e3c',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

        tk.Button(parent, text="⏵️ Весь плейлист",
                  command=self.play_all,
                  bg='#bbdefb', fg='#1976d2',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

    def _create_navigation_buttons(self, parent):
        """Создание кнопок навигации"""
        title = tk.Label(parent, text="⏭️ Навигация",
                         font=("Comic Sans", 10, "bold"),
                         bg='white', fg='#1976d2')
        title.pack(anchor=tk.W, padx=5, pady=(10, 5))

        tk.Button(parent, text="⏮️ Предыдущий",
                  command=self.prev_track,
                  bg='#e1bee7', fg='#7b1fa2',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

        tk.Button(parent, text="⏭️ Следующий",
                  command=self.next_track,
                  bg='#e1bee7', fg='#7b1fa2',
                  font=("Comic Sans", 9), relief='flat', bd=0,
                  padx=10, pady=5, width=20).pack(fill=tk.X, padx=5, pady=2)

    def _create_info_panel(self, parent):
        """Создание информационной панели"""
        info_frame = tk.Frame(parent, bg='white')
        info_frame.pack(fill=tk.X, pady=(20, 0))

        info_title = tk.Label(info_frame, text="ℹ️ Информация",
                              font=("Comic Sans", 10, "bold"),
                              bg='white', fg='#1976d2')
        info_title.pack(anchor=tk.W, padx=5, pady=(0, 5))

        self.current_playlist_label = tk.Label(info_frame,
                                       text="Плейлист: Нет",
                                       font=("Comic Sans", 11),
                                       bg='white', fg='#1976d2')
        self.current_playlist_label.pack(anchor=tk.W, padx=5)

        self.current_label = tk.Label(info_frame, text="Текущий трек: Нет",
                                      font=("Comic Sans", 11),
                                      bg='white', fg='#1976d2')
        self.current_label.pack(anchor=tk.W, padx=5)

        self.status_label = tk.Label(info_frame, text="Статус: Остановлено",
                                     font=("Comic Sans", 10),
                                     bg='white', fg='#90a4ae')
        self.status_label.pack(anchor=tk.W, padx=5, pady=(5, 0))

    def _bind_events(self):
        """Привязка событий к элементам интерфейса"""
        self.playlist_listbox.bind('<<ListboxSelect>>',
                                   self._on_playlist_select)
        self.library_listbox.bind('<<ListboxSelect>>',
                                  self._on_library_select)
        self.root.protocol("WM_DELETE_WINDOW",
                           self.on_closing)

    # Обработчики событий
    def _on_playlist_select(self):
        """Обработка выбора плейлиста"""
        selection = self.playlist_listbox.curselection()
        if selection:
            index = selection[0]
            playlist_name = list(self.playlists.keys())[index]
            self.switch_to_playlist(playlist_name)

    def _on_library_select(self):
        """Обработка выбора в библиотеке"""
        return

    # Методы управления плейлистами
    def create_new_playlist(self):
        """Создать новый плейлист"""
        default_name = "Мой плейлист"
        name = default_name
        counter = 1

        while name in self.playlists:
            name = f"{default_name} {counter}"
            counter += 1

        self.playlists[name] = PlayList()
        self.update_playlists_display()
        self.switch_to_playlist(name)

    def delete_playlist(self):
        """Удалить выбранный плейлист"""
        selection = self.playlist_listbox.curselection()
        if selection:
            index = selection[0]
            playlist_name = list(self.playlists.keys())[index]

            if messagebox.askyesno("Подтверждение",
                                   f"Удалить плейлист '{playlist_name}'?"):
                if self.current_playlist_name == playlist_name:
                    # Переключаемся на первый доступный плейлист
                    if self.playlists:
                        first_playlist = list(self.playlists.keys())[0]
                        self.switch_to_playlist(first_playlist)
                    else:
                        self.switch_to_playlist(None)

                del self.playlists[playlist_name]
                self.update_playlists_display()
                messagebox.showinfo("Ура победа",
                                    f"Плейлист '{playlist_name}' удален!")
        else:
            messagebox.showwarning("Проблемка",
                           "Выберите плейлист для удаления!")

    def switch_to_playlist(self, playlist_name):
        """Переключиться на другой плейлист"""
        self.current_playlist_name = playlist_name
        if playlist_name and playlist_name in self.playlists:
            self.update_active_playlist_display()
            self.current_playlist_label.config(text=
                                       f"Плейлист: {playlist_name}")
        else:
            self.active_playlist_listbox.delete(0, END)
            if self.current_playlist_label:
                self.current_playlist_label.config(text="Плейлист: Нет")
            self.current_playlist_name = None

    def add_to_current_playlist(self):
        """Добавить выбранные треки из библиотеки в текущий плейлист"""
        if not self.current_playlist_name:
            messagebox.showwarning("Проблемка",
                                   "Сначала выберите или создайте плейлист!")
            return

        selected_indices = self.library_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("Проблемка",
                                   "Выберите треки из библиотеки!")
            return

        current_playlist = self.playlists[self.current_playlist_name]
        added_count = 0

        for index in selected_indices:
            track = self.library[index]
            if track not in current_playlist:
                current_playlist.add_track(track)
                added_count += 1

        self.update_active_playlist_display()
        self.update_playlists_display()
        if added_count > 0:
            messagebox.showinfo("Ура победа",
f"Добавлено {added_count} треков в '{self.current_playlist_name}'!")

    # Методы обновления отображения
    def update_playlists_display(self):
        """Обновить отображение списка плейлистов"""
        self.playlist_listbox.delete(0, END)
        for name, playlist in self.playlists.items():
            track_count = len(playlist)
            self.playlist_listbox.insert(END,
                             f"🎵 {name} ({track_count} треков)")

    def update_active_playlist_display(self):
        """Обновить отображение активного плейлиста"""
        if (self.current_playlist_name and
                self.current_playlist_name in self.playlists):
            self.active_playlist_listbox.delete(0, END)
            current_playlist = self.playlists[self.current_playlist_name]
            for i, track in enumerate(current_playlist):
                self.active_playlist_listbox.insert(END,
                                                    f"{i + 1:2d}. 🎶 {track}")

    def update_library_display(self):
        """Обновить отображение библиотеки"""
        self.library_listbox.delete(0, END)
        for i, track in enumerate(self.library):
            self.library_listbox.insert(END,
                            f"{i + 1:3d}. 🎵 {track}")


    # Методы работы с библиотекой
    def add_files(self):
        """Добавить MP3 файлы в библиотеку"""
        files = filedialog.askopenfilenames(
            title="Выберите MP3 файлы",
            filetypes=[("MP3 файлы", "*.mp3"), ("Все файлы", "*.*")]
        )
        added_count = 0
        for file_path in files:
            if file_path.lower().endswith('.mp3'):
                try:
                    track = Composition(file_path)
                    if track not in self.library:
                        self.library.append(track)
                        added_count += 1
                except Exception:
                    continue
        self.update_library_display()
        if added_count > 0:
            messagebox.showinfo("Ура победа",
                                f"Добавлено {added_count} треков в библиотеку")
        else:
            messagebox.showwarning("Проблемка",
                                   "Сначала выбери MP3 файлы")

    def add_folder(self):
        """Добавить MP3 файлы из папки в библиотеку"""
        folder = filedialog.askdirectory(title="Выберите папку с музыкой")
        if folder:
            added_count = 0
            for file_path in Path(folder).rglob("*.mp3"):
                try:
                    track = Composition(str(file_path))
                    if track not in self.library:
                        self.library.append(track)
                        added_count += 1
                except Exception:
                    continue
            self.update_library_display()
            if added_count > 0:
                messagebox.showinfo("Ура победа",
                        f"Добавлено {added_count} треков в библиотеку")
            else:
                messagebox.showinfo("Информация",
                    "В папке не найдено MP3 файлов :(")

    # Методы управления плейлистом
    def remove_from_playlist(self):
        """Удалить выбранный трек из текущего плейлиста"""
        if not self.current_playlist_name:
            messagebox.showwarning("Проблемка", "Сначала выберите плейлист!")
            return

        selection = self.active_playlist_listbox.curselection()
        if selection:
            index = selection[0]
            current_playlist = self.playlists[self.current_playlist_name]
            try:
                track = current_playlist[index]
                current_playlist.remove_track(track)
                self.update_active_playlist_display()
                self.update_playlists_display()
            except (ValueError, IndexError) as e:
                messagebox.showerror("Ошибка", str(e))
        else:
            messagebox.showwarning("Проблемка",
                   "Выберите трек для удаления из плейлиста")

    def move_track_dialog(self):
        """Диалог перемещения трека в текущем плейлисте"""
        if not self.current_playlist_name:
            messagebox.showwarning("Проблемка", "Сначала выберите плейлист!")
            return

        selection = self.active_playlist_listbox.curselection()
        if not selection:
            messagebox.showwarning("Проблемка",
                   "Выберите трек для перемещения")
            return

        current_index = selection[0]
        current_playlist = self.playlists[self.current_playlist_name]
        max_position = len(current_playlist)
        target_index = simpledialog.askinteger(
            "Переместить трек",
            f"Текущая позиция: {current_index + 1}\n"
            f"Введите новую позицию (1-{max_position}):",
            minvalue=1, maxvalue=max_position)

        if target_index is not None:
            try:
                track = current_playlist[current_index]
                current_playlist.move_track(track, target_index - 1)
                self.update_active_playlist_display()
                messagebox.showinfo("Ура победа",
                f"Трек перемещен на позицию {target_index}")
            except (ValueError, IndexError) as e:
                messagebox.showerror("Ошибка", str(e))

    # Методы управления воспроизведением
    def play_all(self):
        """Воспроизвести весь текущий плейлист"""
        if not self.current_playlist_name:
            messagebox.showwarning("Проблемка", "Сначала выберите плейлист!")
            return

        current_playlist = self.playlists[self.current_playlist_name]
        if not current_playlist.size:
            messagebox.showwarning("Проблемка", "В плейлисте нет треков!")
            return

        try:
            current_playlist.play_all()
        except ValueError as e:
            messagebox.showerror("Ошибка", str(e))

    def play_current(self):
        """Воспроизвести выбранный трек из текущего плейлиста"""
        if not self.current_playlist_name:
            messagebox.showwarning("Проблемка", "Сначала выберите плейлист!")
            return

        selection = self.active_playlist_listbox.curselection()
        current_playlist = self.playlists[self.current_playlist_name]

        if selection and current_playlist.size:
            index = selection[0]
            try:
                track = current_playlist[index]
                current_playlist.play_single(track)
            except (ValueError, IndexError) as e:
                messagebox.showerror("Ошибка", str(e))
        else:
            messagebox.showwarning("Проблемка", "Выберите трек в плейлисте!")

    def next_track(self):
        """Следующий трек"""
        if self.current_playlist_name and pygame.mixer.music.get_busy():
            try:
                current_playlist = self.playlists[self.current_playlist_name]
                current_playlist.next_track()
            except Exception as e:
                print(f"Ошибка next_track: {e}")

    def prev_track(self):
        """Предыдущий трек"""
        if (self.current_playlist_name and
                pygame.mixer.music.get_busy()):
            try:
                current_playlist = (
                self.playlists)[self.current_playlist_name]
                current_playlist.previous_track()
            except Exception as e:
                print(f"Ошибка prev_track: {e}")

    def pause(self):
        """Пауза"""
        if self.current_playlist_name:
            try:
                self.playlists[self.current_playlist_name].pause()
            except Exception as e:
                print(f"Ошибка pause: {e}")

    def stop(self):
        """Стоп"""
        if self.current_playlist_name:
            try:
                self.playlists[self.current_playlist_name].stop()
            except Exception as e:
                print(f"Ошибка stop: {e}")

    def on_closing(self):
        """Обработка закрытия приложения"""
        if self.current_playlist_name:
            try:
                self.playlists[self.current_playlist_name].stop()
            except Exception:
                pass
        pygame.mixer.quit()
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    app = MusicPlayerApp(window)
    window.mainloop()
