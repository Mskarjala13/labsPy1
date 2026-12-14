money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен

# TODO Посчитайте количество  месяцев, которое можно протянуть без долгов
months = 0

while money_capital + salary >= spend: # проверка без долгов
    money_capital = money_capital + salary - spend # Остаток денег
    spend *= 1 + increase # Изменение трат с ростом цен
    months += 1

print("Количество месяцев, которое можно протянуть без долгов:", months)
