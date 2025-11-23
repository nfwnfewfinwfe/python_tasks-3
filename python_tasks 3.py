# Умовні конструкції

# 1. Перевірка паролю
password = "password123"
user_password = "password123"  # встановлене значення
if user_password == password:
    print("Ви увійшли в систему")
else:
    print("Неправильний пароль")

# 2. Визначення днів тижня
day_number = 3  # встановлене значення
days = {
    1: "Понеділок",
    2: "Вівторок",
    3: "Середа",
    4: "Четвер",
    5: "Пʼятниця",
    6: "Субота",
    7: "Неділя"
}
if 1 <= day_number <= 7:
    print(days[day_number])
else:
    print("Невірний номер дня тижня")

# Цикли

# 1. Таблиця множення
number = 5
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

# 2. Сума чисел
numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num
print("Сума чисел:", total)

# 3. Факторіал числа
n = 6
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print("Факторіал:", factorial)

# 4. Парні числа від 1 до 50
for i in range(1, 51):
    if i % 2 == 0:
        print(i)

# 5. Пошук простих чисел у діапазоні
start = 1
end = 50
for num in range(start, end + 1):
    if num > 1:
        is_prime = True
        for i in range(2, int(num ** 2) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num)

# Списки

# 1. Робота зі списками
lst = [1, 2, 3]
lst.append(10)
lst.append(20)
lst.remove(10)
print(lst)

# 2. Знаходження суми списку
lst2 = [5, 10, 15]
print(sum(lst2))

# 3. Подвійні значення
lst3 = [1, 2, 3, 4]
doubled = []
for x in lst3:
    doubled.append(x * 2)
print(doubled)

# Кортежі

# 1. Робота з кортежем
fruits = ("яблуко", "банан", "апельсин")
for fruit in fruits:
    print(fruit)

# 2. Об'єднання кортежів
t1 = (1, 2, 3)
t2 = (4, 5, 6)
combined = t1 + t2
print(combined)

# Словники

# 1. Інформація про спортсмена
player = {
    "імʼя": "Лео Мессі",
    "вік": 36,
    "спорт": "Футбол",
    "команда": "Інтер Маямі"
}
print(player)

# 2. Оновлення словника книг
books = {
    "1984": 1949,
    "Майстер і Маргарита": 1967
}
books["Гаррі Поттер"] = 1997
print(books)

# 3. Пошук столиці країни
countries = {
    "Україна": "Київ",
    "Польща": "Варшава",
    "Німеччина": "Берлін"
}
country = "Польща"  # встановлене значення
if country in countries:
    print("Столиця:", countries[country])
else:
    print("Країну не знайдено")
