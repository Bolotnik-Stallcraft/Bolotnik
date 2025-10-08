# Импорт необходимых библиотек
from ultralytics import YOLO  # для работы с YOLO моделью
import cv2  # для работы с изображениями
import numpy as np  # для математических операций
from PIL import ImageGrab  # для захвата скриншотов экрана
import ctypes  # для низкоуровневого управления мышью через Windows API
import time  # для работы с задержками
import keyboard  # для отслеживания нажатия клавиш
import random  # для добавления случайности (анти-детект)
import time
import threading
import win32api
import win32con
from pynput import keyboard

# Загрузка обученной YOLO модели
model = YOLO('C:\\Raspoz\\Bolotnik\\Bolotnik.pt')
# Получение словаря с названиями классов из модели
class_names = model.names
# Список врагов, которых мы будем отслеживать
enemys = ["Pig",]

MOUSEEVENTF_LEFTDOWN = 0x0002    # Левая кнопка нажата
MOUSEEVENTF_LEFTUP = 0x0004      # Левая кнопка отпущена

def left_click():
    """Одиночный левый клик"""
    # Нажатие левой кнопки
    ctypes.windll.user32.mouse_event(MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
    # Короткая задержка (имитация реального клика)
    ctypes.windll.user32.mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)

def game_aim(target_x, target_y):
    """
    Функция для плавного перемещения мыши к целевым координатам
    target_x, target_y - целевые координаты на экране
    """
    # Создаем структуру POINT для хранения координат курсора
    point = ctypes.wintypes.POINT()
    # Получаем текущую позицию курсора и сохраняем в структуру point
    ctypes.windll.user32.GetCursorPos(ctypes.byref(point))
    """ctypes.windll - доступ к DLL библиотекам Windows

        user32 - системная библиотека Windows для пользовательского интерфейса

        GetCursorPos - функция из Windows API для получения позиции курсора

        ctypes.byref(point) - передача указателя на структуру POINT"""
    current_x, current_y = point.x, point.y

    
    
    # Текущее координаты найденого объекта - координаты мыши
    dx = int(target_x - current_x)  # смещение по оси X
    dy = int(target_y - current_y)  # смещение по оси Y
    
    # Ограничиваем максимальное смещение для безопасности
    # чтобы мышь не улетала слишком далеко за один раз
    max_move = 500
    dx = max(min(dx, max_move), -max_move)  # ограничиваем от -300 до 300
    dy = max(min(dy, max_move), -max_move)  # ограничиваем от -300 до 300
    
    # Рассчитываем количество шагов для плавности перемещения
    # Чем больше смещение, тем больше шагов
    #steps = max(3, abs(dx) // 50)  # минимум 3 шага, максимум зависит от расстояния
    
    steps = 1
    # Плавное перемещение мыши небольшими шагами
    for i in range(steps):
        # Вычисляем размер одного шага
        step_x = dx // steps  # шаг по X
        step_y = dy // steps  # шаг по Y
        
        # Выполняем относительное перемещение мыши
        # 0x0001 - флаг относительного перемещения
        ctypes.windll.user32.mouse_event(0x0001, step_x, step_y, 0, 0)
        
        # Небольшая задержка между шагами для плавности
        time.sleep(0.01)
        left_click()
'''Движение'''
class FastMouseMover_d:
    def init(self):
        self.active = True
        self.speed = 8  # Увеличенная скорость
        self.delay = 0.002  # Минимальная задержка
        
    def move_mouse(self):
        """Основной цикл движения мыши"""
        while self.active:
            win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, 0, self.speed, 0, 0)
            time.sleep(self.delay)
    
    def on_press(self, key):
        """Обработка клавиш"""
        if key == keyboard.Key.f12:
            self.active = not self.active
            print(f"{'Старт' if self.active else 'Стоп'}")
        
    def start(self):
        """Запуск программы"""
        print("Автодвижение мыши - F12: вкл/выкл, ESC: выход")
        
        # Запуск движения в отдельном потоке
        thread = threading.Thread(target=self.move_mouse, daemon=True)
        thread.start()
        
        # Слушатель клавиатуры
        with keyboard.Listener(on_press=self.on_press) as listener:
            listener.join()

class FastMouseMover_r:
    def init(self):
        self.active = True
        self.speed = 8  # Скорость движения
        self.delay = 0.002  # Задержка
        
    def move_mouse(self):
        """Движение мыши вправо"""
        while self.active:
            win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, self.speed, 0, 0, 0)
            time.sleep(self.delay)
    
    def on_press(self, key):
        """Обработка клавиш"""
        if key == keyboard.Key.f12:
            self.active = not self.active
            print(f"{'Старт' if self.active else 'Стоп'}")
    
    def start(self):
        """Запуск программы"""
        print("Автодвижение мыши ВПРАВО - F12: вкл/выкл, ESC: выход")
        
        thread = threading.Thread(target=self.move_mouse, daemon=True)
        thread.start()
        
        with keyboard.Listener(on_press=self.on_press) as listener:
            listener.join()
class FastMouseMover_l:
    def init(self):
        self.active = True
        self.speed = -8  # Отрицательная скорость для движения влево
        self.delay = 0.002
        
    def move_mouse(self):
        """Движение мыши влево"""
        while self.active:
            win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, self.speed, 0, 0, 0)
            time.sleep(self.delay)
    
    def on_press(self, key):
        """Обработка клавиш"""
        if key == keyboard.Key.f12:
            self.active = not self.active
            print(f"{'Старт' if self.active else 'Стоп'}")
       
    def start(self):
        """Запуск программы"""
        print("Автодвижение мыши ВЛЕВО - F12: вкл/выкл, ESC: выход")
        
        thread = threading.Thread(target=self.move_mouse, daemon=True)
        thread.start()
        
        with keyboard.Listener(on_press=self.on_press) as listener:
            listener.join()
# Основной бесконечный цикл программы
while True:
    # Захват скриншота всего экрана
    screenshot = ImageGrab.grab()
    # Преобразование PIL изображения в numpy массив
    frame = np.array(screenshot)
    # Конвертация из RGB в BGR (OpenCV использует BGR формат)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    
    # Детекция объектов на кадре с помощью YOLO
    # conf=0.3 - минимальная уверенность для детекции (30%)
    # verbose=False - отключаем лишний вывод в консоль
    results = model.predict(frame, conf=0.3, verbose=False)
    """abs(dx) - абсолютное значение смещения по X (всегда положительное)

        abs(dx) // 50 - целочисленное деление на 50

        max(3, ...) - выбирает большее из двух значений"""

    # Обработка результатов детекции
    for result in results:
        # Получаем bounding boxes обнаруженных объектов
        boxes = result.boxes
        # Проверяем, что объекты обнаружены
        if boxes is not None and len(boxes) > 0:
            # Перебираем все обнаруженные объекты
            for box in boxes:
                # Получаем координаты bounding box'а
                # xyxy[0] - формат [x1, y1, x2, y2] где:
                # (x1, y1) - левый верхний угол, (x2, y2) - правый нижний угол
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                
                # Получаем ID класса объекта
                class_id = int(box.cls[0])
                # Получаем название класса по ID
                class_name = class_names[class_id]

                # Проверяем, является ли объект врагом
                if class_name in enemys:
                    # Вычисляем центр bounding box'а
                    center_x = (x1 + x2) / 2  # центр по X
                    center_y = (y1 + y2) / 2  # центр по Y
                    
                    # Вывод информации в консоль для отладки
                    print(f"Обнаружен {class_name} в ({center_x:.0f}, {center_y:.0f})")
                    
                    # Перемещаем мышь к центру обнаруженного врага
                    game_aim(center_x, center_y)
                    
                    Закомментированный код для авто-выстрела:
                    ctypes.windll.user32.mouse_event(0x0002, 0, 0, 0, 0)  # Нажатие ЛКМ
                    time.sleep(0.1)  # Задержка перед отпусканием
                    ctypes.windll.user32.mouse_event(0x0004, 0, 0, 0, 0)  # Отпускание ЛКМ

    # Проверка нажатия клавиши 'q' для выхода из программы
    if keyboard.is_pressed('q'):
        break  # выход из цикла

    # Задержка между обработкой кадров для снижения нагрузки на CPU
    time.sleep(0.1)  # 100 мс задержка


