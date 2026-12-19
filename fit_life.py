# Проект FitLife - MVP версия 1.0

# Константы для расчёта нормы воды
WATER_PER_KG = 30
ML_PER_LITER = 1000

# 1. Знакомство
user_name = input('Как тебя зовут? ')

while True:
    try:
        user_age = int(input('Сколько тебе лет? (например, 22): '))
        break
    except ValueError:
        print('Ошибка! Введи возраст целым числом.')

# 2. Сбор данных
while True:
    try:
        user_weight = float(input(
            'Сколько ты весишь (кг)? (например, 75.5): '
        ))
        break
    except ValueError:
        print('Ошибка! Введи вес числом.')


while True:
    try:
        user_height = float(input(
            'Какой у тебя рост (м)? (например, 1.75): '
        ))
        if user_height <= 0:
            print('Ошибка! Рост должен быть больше нуля.')
            continue
        break
    except ValueError:
        print('Ошибка! Введи рост числом.')
# Формула ИМТ: вес разделить на (рост в квадрате)
bmi = user_weight / (user_height ** 2)
bmi = round(bmi, 1)

# Подсчет воды: вес * 30 мл
water_ml = user_weight * WATER_PER_KG
water_l = water_ml / ML_PER_LITER

# 4. Вывод красивого результата
print(f'Привет, {user_name}!')

print(f'Тебе {user_age} лет.')
print(f'Твой индекс массы тела: {bmi}')
print(f'Рекомендуемая норма воды: {water_l:.2f} л. в день.')
print('Расчет окончен. Будьте здоровы!')
