# Вариант №1, 6202 - Беляков Илья
import numpy as np
import math
import matplotlib.pyplot as plt
from scipy.optimize import fsolve
import scipy as scp
import sympy as sp
from sympy import integrate as sym_integrate
from scipy import integrate as sci_integrate
def task_1 ():
    print("Задание №1:")
    A = np.random.randint(0,10,(5,5))
    print("\nИсходная матрица:\n",A)
    A_transposed = np.transpose(A)
    print("\nТранспонированная матрица:\n",A_transposed)
    det = float(np.linalg.det(A_transposed))
    print("\nОпределитель матрицы:\n",det)
def task_2 ():
    print("Задание №2:")
    M = np.random.randint(0,10,(5,5))
    V = np.random.randint(0,10,(5,1))
    print("\nИсходная матрица:\n", M)
    print("\nИсходный вектор:\n", V)
    mult = np.dot(M, V)
    print("\nРезультат умножения матрицы на вектор:\n", mult)
def task_3 ():
    print("Задание №3:")
    x, y = sp.symbols ('x y')
    expression = (2*x + 3*y)**2 - (4*x*y / 3) * (x - y)
    print("\nИсходное выражение:\n", expression)
    simplified_expression = sp.expand(expression)
    print("\nУпрощённое выражение:\n", simplified_expression)
    value = simplified_expression.subs({x: 1.038, y: sp.sqrt(7)})
    print("\nЗначение выражения при x=1.038, y=sqrt(7):\n", value.evalf())
def task_4 ():
    print("Задание №4:")
    x, y = sp.symbols("x y")
    expression = (2 * x + 3 * y) ** 2 - (4 * x * y / 3) * (x - y)
    print("\nИсходное выражение:\n", expression)
    diff_x = sp.expand(sp.diff(expression, x))
    print("\nЧастная производная по x:\n", diff_x)
    diff_y = sp.expand(sp.diff(expression, y))
    print("\nЧастная производная по y:\n", diff_y)
def task_5 ():
    print("Задание №5:")
    M = np.array([[1, 0, -1], [-1,-1, 3], [1, -2, -4]])  # Матрица (левая часть системы)
    V = np.array([1, -3, 5])  # Вектор (правая часть системы)
    result = np.linalg.solve(M, V)
    print(f"\nРешение системы уравнений через NumPy:\n x1 = {result[0]}\n x2 = {result[1]}\n x3 = {result[2]}")

    x1, x2, x3 = sp.symbols('x1 x2 x3')
    eq1 = sp.Eq(x1 - x3, 1)
    eq2 = sp.Eq(-x1 - x2 + 3 * x3, -3)
    eq3 = sp.Eq(x1 - 2 * x2 - 4 * x3, 5)
    solution_sympy = sp.solve((eq1, eq2, eq3), (x1, x2, x3))
    print("\nРешение системы уравнений через SymPy:")
    print(solution_sympy)

def task_6():
    print("Задание №6:")
    x = sp.symbols('x')
    expression = sp.sqrt(x) + x ** sp.Rational(2, 3)
    print("\nИсходное подынтегральное выражение:\n", expression)
    result_sympy = sym_integrate(expression,(x,0,1))
    print("\nВычисление интеграла с помощью библиотеки SymPy:\n", result_sympy)

    function = lambda x: np.sqrt(x) + x ** (2 / 3)
    result_scipy, error = sci_integrate.quad(function, 0, 1)
    print("\nВычисление интеграла с помощью библиотеки SciPy:\n", result_scipy)
def task_7():
    print("Задание №7:")
    x,y = sp.symbols('x y')
    expression = (x - y) * sp.exp(y)
    print("\nИсходное подынтегральное выражение:\n", expression)
    result_sympy = sym_integrate(expression, (x, 2*y, y), (y, -1, 1))
    print("\nВычисление двойного интеграла с помощью библиотеки SymPy:\n", result_sympy)

    function = lambda x,y: (x - y) * np.exp(y)
    result_scipy, error = sci_integrate.dblquad(function, -1, 1, lambda y: 2 * y, lambda y: y)
    print("\nВычисление двойного интеграла с помощью библиотеки SciPy:\n", result_scipy)

def task_8():
    x = np.linspace(-5, 10, 500) # Создаем массив из 500 точек от -5 до 10, начинаем с -5, так как корень из x+5 не существует при меньших значениях.

    y1 = 3 * np.sin(x) # Прописываем первую функцию
    y2 = np.sqrt(x + 5) # Прописываем вторую функцию

    # Ищем точки пересечению функций
    def find_intersection(x_guess):
        return 3 * np.sin(x_guess) - np.sqrt(x_guess + 5)

    points = []
    # Примерно предполагаем, где находятся корни
    for guess in [-4, 2]:
        root = fsolve(find_intersection, guess)
        points.append((root[0], 3 * np.sin(root[0])))# root[0] - это само число x, y считаем через подстановку x в любую из функций.

    plt.figure(figsize=(10, 6), dpi=100) # Прописываем размер окна и плотность пикселей
    ax = plt.subplot(111) # Создаем область рисования графиков

    # Убираем верхнюю и правую границу окна
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')

    # Переносим нижнюю и левую оси в точку (0,0)
    ax.xaxis.set_ticks_position('bottom')
    ax.spines['bottom'].set_position(('data', 0))
    ax.yaxis.set_ticks_position('left')
    ax.spines['left'].set_position(('data', 0))

    # Прописываем визуальное построение графиков
    plt.plot(x, y1, color="blue", linewidth=2, label=r"$y = 3\sin(x)$")
    plt.plot(x, y2, color="red", linewidth=2, label=r"$y = \sqrt{x+5}$")

    # Прописываем ручное деление по оси x, чтобы через pi оно было
    plt.xticks(
        [-1.5 * np.pi, -np.pi, -0.5 * np.pi, 0, 0.5 * np.pi, np.pi, 1.5 * np.pi, 2 * np.pi, 2.5 * np.pi, 3 * np.pi],
        [r'$-3\pi/2$', r'$-\pi$', r'$-\pi/2$', '', r'$\pi/2$', r'$\pi$', r'$3\pi/2$', r'$2\pi$', r'$5\pi/2$', r'$3\pi$']
    )
    # Для оси y не рисуем ноль, чтобы было визуально красивее
    plt.yticks([-3, -2, -1, 0, 1, 2, 3, 4], [-3, -2, -1, '', 1, 2, 3, 4])

    # Рисуем отдельно общий красивый ноль
    ax.text(-0.1, -0.15, '0', ha='right', va='top', fontsize=11)

    for px, py in points:
        plt.scatter(px, py, color='orange', s=50, zorder=5) # Рисуем точку пересечения
        plt.annotate(f'({px:.2f}, {py:.2f})', xy=(px, py), xytext=(px - 0.1, py + 0.48), fontsize=9, color='darkorange') # Подписываем координаты точек пересечения


    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False) # Рисуем стрелку в конце оси X.
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False) # Рисуем стрелку в конце оси Y

    plt.xlabel('x', loc='right', fontsize=12) # Прописываем x для оси Ox
    plt.ylabel('y', loc='top', rotation=0, fontsize=12) # # Прописываем y для оси Oy
    plt.title('Графики функций $y=3\sin(x)$ и $y=\sqrt{x+5}$')

    plt.grid(alpha=0.3) # Рисуем полупрозрачную сетку
    plt.legend(loc='upper left') # Отображаем легенду рядом с графиками
    ax.format_coord = lambda x, y: f'x={x:.2f}, y={y:.2f}' # Для отображения числовых x и y справа снизу
    plt.savefig('graphic.png', dpi=300, bbox_inches='tight')
    plt.show() # Выводим полученный результат на экран
task_1()
task_2()
task_3()
task_4()
task_5()
task_6()
task_7()
task_8()

