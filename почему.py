from pynput import keyboard
import pygame
import os

# --- НАСТРОЙКИ ---
# Убедись, что этот путь правильный!
SOUND_FILE = r"C:\Users\smail\OneDrive\Рабочий стол\почему\почему.mp3"

# Скан-коды клавиш для слова "почему" (П-О-Ч-Е-М-У)
# Эти коды соответствуют кнопкам G, J, X, T, V, E
TARGET_CODES = [71, 74, 88, 84, 86, 69] 
# -----------------

pygame.mixer.init()

if not os.path.exists(SOUND_FILE):
    print(f"ОШИБКА: Файл {SOUND_FILE} не найден!")
else:
    sound = pygame.mixer.Sound(SOUND_FILE)
    print("Программа запущена! Печатай 'почему' в любом месте.")

current_step = 0

def on_press(key):
    global current_step
    try:
        # Проверяем код нажатой клавиши (vk — это виртуальный код в Windows)
        if hasattr(key, 'vk') and key.vk == TARGET_CODES[current_step]:
            current_step += 1
            if current_step == len(TARGET_CODES):
                sound.play()
                current_step = 0
        else:
            current_step = 0
    except Exception as e:
        current_step = 0

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
