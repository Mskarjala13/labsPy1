numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]
 #TODO заменить значение пропущенного элемента средним арифметическим

sum1 = sum(numbers [5:])+sum(numbers [:4]) # сумма без None

lenght1 = len(numbers [5:])+len(numbers [:4])+1 #количество элементов

avg = sum1 / lenght1 # среднее

numbers[4] = avg
print("Измененный список:", numbers)
