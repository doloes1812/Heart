import math
from turtle import *

colormode(255)

def heart(k):
    return 15*math.sin(k)**3

def heart1(k):
    return 12*math.cos(k)-5*math.cos(2*k)-2*math.cos(3*k)-3*math.cos(4*k)

try:
    speed(0)
    bgcolor('black')
    setup(800, 800)
    
    t_text = Turtle()
    t_text.hideturtle()
    t_text.penup()
    t_text.color('white')
    
    name = "Nguyễn Kim Tứ"
    date = "28/8/2007"
    total_len = len(name) + len(date)
    
    for i in range(6000):
        goto(heart(i)*20, heart1(i)*20)
        pencolor(255, 182, 193)
        
        if i % 10 == 0:
            step = i // 10
            
            if step <= total_len + 1:
                t_text.clear()
                
                current_name = name[:step]
                t_text.goto(0, -50)
                t_text.write(current_name, align="center", font=("Arial", 24, "bold"))
                
                if step > len(name):
                    current_date = date[:step - len(name)]
                    t_text.goto(0, -100)
                    t_text.write(current_date, align="center", font=("Arial", 20, "normal"))
    
    hideturtle()
    done()
    
except Terminator:
    pass