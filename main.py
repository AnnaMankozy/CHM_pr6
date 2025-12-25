import numpy as np

def f(x):
    return (1.8 + x) / (x**3 + 4.8)

# g(x) — 4-та похідна ЯК У МЕТОДИЧЦІ
def g(x):
    return (
        432 * x**3 / (x**3 + 4.8)**3
        - 24 / (x**3 + 4.8)**2
        - 648 * x**6 / (x**3 + 4.8)**4
        + 360 * x**2 * (x + 1.8) / (x**3 + 4.8)**3
        - 1944 * x**5 * (x + 1.8) / (x**3 + 4.8)**4
        + 1944 * x**8 * (x + 1.8) / (x**3 + 4.8)**5
    )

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

# автоматичний пошук p та g(p)
xs = np.linspace(a, b, 10000)
gs = g(xs)

idx = np.argmax(gs)
p = xs[idx]
gp = gs[idx]

print(f"p := Maximize(g, x) = {p:.3f}")
print(f"g(p) = {gp:.3f}")

# формула для m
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
    print(f"Крок інтегрування h: {h:.6f}")
    print(f"Кількість точок n = 2m = {n}")
    print(f"Результат Simpson = {res:.8f}")

    return res

print("\nIII. СКЛАДЕНА ФОРМУЛА СІМПСОНА (ІТЕРАЦІЙНО)")

iterations = 0
m_current = m

I_prev = simpson_calc(m_current, iterations + 1)

while True:
    iterations += 1
    m_current *= 2

    I_curr = simpson_calc(m_current, iterations + 1)
    runge_error = abs(I_curr - I_prev) / 15

    print(f"Оцінка похибки R = {runge_error:.3e}")

    if runge_error < eps:
        break

    I_prev = I_curr

print("\nIV. ПРАВИЛО РУНГЕ (ПІДСУМОК)")
print(f"R = {runge_error:.3e}")
print(f"Умова R < e: {runge_error:.3e} < {eps} — Виконується")

print(f"\nДосягнута точність e = {eps}")
print(f"Інтеграл = {I_curr:.6f}")
print(f"Кількість ітерацій: {iterations}")
print(f"Фінальна похибка R = {runge_error:.3e}")
