import turtle


def koch_line(turt, length, level):
    if level == 0:
        turt.forward(length)
        return

    length = length / 3
    koch_line(turt, length, level - 1)
    turt.left(60)
    koch_line(turt, length, level - 1)
    turt.right(120)
    koch_line(turt, length, level - 1)
    turt.left(60)
    koch_line(turt, length, level - 1)


def koch_snowflake(turt, length, level):
    for _ in range(3):
        koch_line(turt, length, level)
        turt.right(120)


def main():
    level = int(input("Recursion level: "))
    length = 300

    screen = turtle.Screen()

    t = turtle.Turtle()
    t.speed(0)

    t.penup()
    t.goto(-length / 2, length / 3)
    t.pendown()

    koch_snowflake(t, length, level)

    t.hideturtle()
    screen.mainloop()


main()
