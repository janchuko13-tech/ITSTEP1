import logging

logging.basicConfig(
    filename="errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    number = int(input("Введіть число: "))
    result = 100 / number
    print("Результат:", result)

except Exception as e:
    logging.error(f"Виникла помилка: {e}")
    print("Сталася помилка! Перевірте файл errors.log")