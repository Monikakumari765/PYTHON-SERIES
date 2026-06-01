# math module =it is built in python library for mthematical operations.
# important function include trignometry,logarithmic,constant,power operations.

# important constants= math pi (3.14159) math.e=euler's number(2.71828)
# trigonometric functions = math.sin(x)=sine, math.cos(x)=cosine, math.tan(x)=tangent
# all trigonometric function in radians not iin viva.

# degree radian conversion:
# radian conversion to degree: =math.radian(angle)
# degree to radian conversion: =math.degrees(value)


# Degrees=Radians×(180/π) 
# 1 radian = 57.2958° approximately.(from chatgpt)

# power and roots:
# math.pow(x,y) = x raised to the power of y
# area of circle = (math.pi)(with.pow(r,2))

# square root =math.sqrt(x) =square root 
# logarithmic function:
# math.log(x) =natural log = log base e
# math.log10(x) =log base 10(x)

# rounding function:
# math.ceil(x) =rounds up =  example =math.ceil(5.45) = 6
# math.floor(x) =rounds down = example = math.floor(5.45)=5

#factorial=math.factorial(n) =n! 
# round () = it is used to round numbers .
# syntax
# round(number , digits )
# number =value to be rounded 
# digits =number of decimal places
# x=round(4.6).print(x) ,output=5
# x=round (3.14159,2) , output=3.14

# concept of round off = if the number ends in 0.5 , python rounds to nearest even number.
# rounding off example:
# 4.1=4, 4.4=4, 4.5=4, 4.6=5, 4.9=5(agar even hua to nhi change hoga 
# (agar odd hua to 1 add hoga), 5.5=6, 6.5=6.

# round to nearest 10 =round(154,-1)=150
# round to nearest 100 =round(155,-2)=100


# turtle handles drawing and graphics in python.
# math handles calculation of positions.
# math gives (x,y)
# turtle draws at (x,y)

# import turtle 
# import turtle
# screen = turtle.Screen()
# t = turtle.Turtle()
# screen()=creates window
# Turtle()=creates drawing objects
# turtle movement = forward(distance), backward(distance), right(angle), left(angle)=rotate left,right.
# goto(x,y) = moves turtle to specific coordinates
# penup()=stop, pendown()=start drawing, pensize(width)=set pen width, pencolor(color)=set pen color, 
# fillcolor(color)=set fill color, begin_fill()=start filling shape, end_fill()=stop filling shape.


# shapes and speed 
# speed(0)=fastest cursor movement,
# hideturtle()=hide cursor, shape("rectangle")=change cursor shape

import turtle
import math

# screen setup
screen = turtle.Screen()
screen.bgcolor("white")

# Turtle for circle
big = turtle.Turtle()
big.hideturtle()
big.speed(0)

# draw big circle
big.penup()
big.goto(0, -100)
big.pendown()
big.circle(100)

# turtle for moving object
small = turtle.Turtle()
small.shape("circle")
small.color("blue")
small.penup()
small.speed(0)

# ellipse parameters
a = 150  # horizontal radius
b = 80   # vertical radius

for angle in range(0, 360, 2):
    y = a * math.cos(math.radians(angle))
    x = b * math.sin(math.radians(angle))
    small.goto(x, y)
    
turtle.done()






