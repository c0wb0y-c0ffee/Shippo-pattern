import turtle


def square (t, side):
    ''' draws a square, start: East, end: East'''
    for i in range(4):
        t.forward(side)
        t.right(90)

        
def shippo(t, side, n):
    '''draws traditional shippo pattern, start: East, end: East'''
    square (t, side)
    d = side/n
    r = d/2
    start_x, start_y = t.xcor(), t.ycor()
    for i in range(n):
        for j in range(n):
            t.penup()
            cx = start_x + r + (j * d)
            cy = start_y - d - (i * d)
            t.goto(cx, cy)
            t.pendown()
            t.circle(r)
            
    for i in range(n - 1):
        for j in range(n - 1):
            t.penup()
            cx = start_x + d + (j * d)
            cy = start_y - d - r - (i * d)
            t.goto(cx, cy)
            t.pendown()
            t.circle(r)
    t.penup()
    t.goto(start_x, start_y)
    t.pendown()
    
    t.forward(r)
    t.right(90)
    for k in range(4):
        for m in range(n-1):
            t.circle(r, 180)
            t.right(180)
        t.circle(r, 90)
        t.right(180)
        
    t.left(90)
    t.penup()
    t.goto(start_x, start_y)
    t.pendown()

bg = turtle.Screen()
bg.tracer(0)
t = turtle.Turtle()
t.speed(0)
t.pensize(2)
side = 1000

shippo(t, side, 15)
    
bg.update()
