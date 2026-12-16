# Управление черепашкой при помощи мыши клавиатуры. Создание всплывающих окон.
# ============================================================
import turtle

# ============================================================
# Создание окна и черепашки
# ============================================================

screen = turtle.Screen()
screen.setup(900, 700)
screen.title("Управление черепашкой и всплывающие окна")
screen.bgcolor("white")

# основная черепашка
tur = turtle.Turtle()
tur.shape("turtle")
tur.speed(3)
tur.pensize(3)
tur.pencolor("black")

color = "black"  # цвет кисти (пока чёрный)


# ============================================================
# Функции для выполнения действий в программе
# ============================================================

# Запрашивает цвет кисти черепашки
def change_color():
    global color  # # разрешаем функции изменять глобальную переменную color (созданную снаружи этой функции)

    # Создаём всплывающее окно для ввода цвета и обновляем цвет кисти при помощи pencolor()
    color = screen.textinput("Цвет кисти", "Каким цветом будем рисовать? (black/red/green/blue/yellow")
    tur.pencolor(color)  # цвет, которым рисует черепашка
    tur.color(color)  # цвет самой черепашки

    screen.listen()  # подключаем главное окно к мыши и клавиатуре снова, так как оно отключилось после создания всплывающего окна


# Функции движения черепашки
def move_forward():
    tur.forward(50)


def move_backward():
    tur.backward(50)


# Функции поворота черепашки
def look_right():
    tur.setheading(0)  # вправо


def look_up():
    tur.setheading(90)  # вверх


def look_left():
    tur.setheading(180)  # влево


def look_down():
    tur.setheading(270)  # вниз


# Перемещает черепашку в точку клика
def go_to_click(x, y):
    tur.penup()
    tur.goto(x, y)
    tur.pendown()


# ============================================================
# Основная программа: подключение клавиш и мыши
# ============================================================

screen.listen()  # подключаем обработку клавиш в главном окне screen

# Движение - стрелки
screen.onkey(move_forward, "Up")
screen.onkey(move_backward, "Down")

# Направление черепашки - WASD
screen.onkey(look_right, "d")
screen.onkey(look_up, "w")
screen.onkey(look_left, "a")
screen.onkey(look_down, "s")

# Перемещение по клику мыши
screen.onscreenclick(go_to_click)

# Изменение цвета кисти при нажатии на пробел
screen.onkey(change_color, "space")

turtle.done()
