# TODO Найдите количество книг, которое можно разместить на дискете
# Параметры книги
pages = 100          # количество страниц
lines = 50           # количество строк на странице
chars_per_line = 25  # количество символов в строке
bytes_per_char = 4   # вес одного символа в байтах

# Объем дискеты (1.44 Мб переводим в байты)
floppy_size_mb = 1.44
floppy_size_bytes = floppy_size_mb * 1024 * 1024

# Вычисляем объем одной книги в байтах
book_size_bytes = pages * lines * chars_per_line * bytes_per_char

# Находим целое количество книг

books_count_int = int(floppy_size_bytes // book_size_bytes)

print("Количество книг, помещающихся на дискету:", books_count_int)
