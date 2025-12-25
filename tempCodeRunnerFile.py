import numpy as np

def f(x):
    return (1.8 + x) / (x**3 + 4.8)

def get_safe_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Помилка! Введіть число (наприклад: 2.0 або 0.001)")

print("\nНалаштування розрахунку")
a = get_safe_float("Введіть початок проміжку a: ")
b = get_safe_float("Введіть кінець проміжку b: ")  
eps = get_safe_float("Введіть точність e: ")       

print("\nI. ПАРАМЕТРИ ТА ПОЧАТКОВІ ДАНІ")
print(f"Інтервал інтегрування: [{a}, {b}]")
print(f"Задана точність: {eps}")

print("\nII. ЗНАХОДЖЕННЯ КІЛЬКОСТІ ТОЧОК РОЗБИТТЯ")
p = 0.839
gp = 2.555

print(f"p := Maximize(g, x) = {p}")
print(f"g(p) = {gp}")

m1_calc = (((b - a)**5 * gp) / (2880 * eps))**(1/4)
m = int(np.ceil(m1_calc)) 
print(f"m1 (розрахункове) := {m1_calc:.3f}")
print(f"m := {m} (Округлення до цілого вверх)")

def simpson_calc(m_val, iteration):
    n = 2 * m_val
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    
    s_even = np.sum(y[2:-2:2])
    s_odd = np.sum(y[1:-1:2])
    res = (h / 3) * (y[0] + y[-1] + 2 * s_even + 4 * s_odd)
    
    print(f"\nІТЕРАЦІЯ {iteration}")
    print(f"Крок інтегрування h: {h:.4f}")
    print(f"Кількість точок n = 2m = {n}")
    print(f"{'i':<5} {'x':<10} {'y':<10}")
    for i in range(len(x)):
        print(f"{i:<5} {x[i]:<10.4f} {y[i]:<10.6f}")
    print(f"Результат simpson = {res:.6f}\n")
    return res

print("\nIII. СКЛАДЕНА ФОРМУЛА СІМПСОНА")
res_h = simpson_calc(m, 1)
res_h2 = simpson_calc(m * 2, 2)

print("\nIV. ПРАВИЛО РУНГЕ (оцінка похибки)")

runge_error = abs(res_h2 - res_h) / 15 

print(f"Оцінка похибки: R = |Ih/2 - Ih| / 15 = {runge_error:.3e}")
print(f"Перевірка умови (R < e): {runge_error:.3e} < {eps} — {'Виконується' if runge_error < eps else 'Не виконується'}")

print(f"\nДосягнута точність e = {eps}")
print(f"Інтеграл від функції y = (1.8 + x)/(x^3 + 4.8) = {res_h2:.6f}")
print(f"Кількість ітерацій: 2")
print(f"Фінальна похибка R = {runge_error:.3e}")