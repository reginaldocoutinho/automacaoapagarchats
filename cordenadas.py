import pyautogui
import time

print("Move o mouse para o ponto desejado. Você tem 5 segundos...")
time.sleep(8)

# Pega a posição atual do mouse
x, y = pyautogui.position()
print(f"As coordenadas do mouse são: x={x}, y={y}")
