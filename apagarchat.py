import pyautogui
import time


print("Abra o Chrome no ChatGPT e maximize a janela. O script vai começar em 5 segundos...")
time.sleep(5)


for i in range(7):
    print(f"Repetição {i + 1}")
    pyautogui.click(x=217, y=516)
    time.sleep(1)
    pyautogui.click(x=262, y=671)
    time.sleep(1)
    pyautogui.click(x=821, y=581)
    time.sleep(5)

pyautogui.press("enter")

print("Mensagem enviada!")