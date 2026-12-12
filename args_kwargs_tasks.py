# =========================================================
# Тема: *args, **kwargs
# =========================================================

# 1. Функция numbers(*args) — принимает 6 чисел и возвращает их сумму
def numbers(*args):
    if len(args) != 6:
        raise ValueError("Функция numbers() должна принимать ровно 6 чисел")
    return sum(args)


# 2. Функция multiply(*args) — перемножает все переданные числа и возвращает результат
def multiply(*args):
    if not args:
        return 0
    result = 1
    for num in args:
        result *= num
    return result


# 3. Функция find_max(*args) — принимает любое количество чисел и возвращает самое большое
def find_max(*args):
    if not args:
        raise ValueError("Передайте хотя бы одно число")
    return max(args)


# 4. Функция count_info(**kwargs) — принимает произвольное количество именованных аргументов и возвращает их количество
def count_info(**kwargs):
    return len(kwargs)


# 5. Функция good_grades(**kwargs) — выводит имена учеников, у которых оценка не меньше 4
def good_grades(**kwargs):
    for name, grade in kwargs.items():
        if grade >= 4:
            print(name)


if __name__ == "__main__":
    print("1. numbers:", numbers(1, 2, 3, 4, 5, 6))
    print("2. multiply:", multiply(2, 3, 4))
    print("3. find_max:", find_max(4, 12, 7, 25, 9))
    print("4. count_info:", count_info(name="Ali", age=20, city="Tashkent"))
    print("5. good_grades:")
    good_grades(Ali=5, Vali=3, Sara=4, Anna=2)
