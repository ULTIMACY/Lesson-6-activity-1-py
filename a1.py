# importing the library
import turtle

# creating canvas
turtle.Screen().bgcolor("Orange")

sc = turtle.Screen()
sc.setup(800,600)


#turtle object creation
board = turtle.Turtle()
board.speed("slowest")

# creating a square
for i in range(4):
    board.degrees(90)
    board.forward(100)
    board.right(90)
    
    

#keep window open
turtle.done()