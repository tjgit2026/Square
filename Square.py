import turtle

screen = turtle.Screen()
t = turtle.Turtle()

colors = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(6):
    screen.bgcolor(colors[i])  # Change background color
    t.forward(100)   # Move forward 100 pixels
    t.left(90)       # Turn left 90 degrees

turtle.done()