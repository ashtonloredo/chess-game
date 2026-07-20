import turtle as t
from turtle import Turtle
from coordinates import coordinates as coordinate

white = "white"
black = "black"
window = t.Screen()
window.title("Chess")
window.bgcolor(white)

class Chess(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.square_size = 60
        self.speed(0)
        self.piece_pos = (0,0)
    
    def display_piece(self):
        self.penup()
        self.goto(*self.piece_pos)
        self.pendown()
    
    def display_board(self):
        self.penup()
        self.goto(-(self.square_size * 4), -(self.square_size * 4))
        self.pendown()

        for i in range(4):
            self.forward(self.square_size * 8)
            self.left(90)

        x_left = self.xcor()

        def square():
            self.color(black)
            self.fillcolor(black)
            self.begin_fill()
            for i in range(4):
                self.forward(self.square_size)
                self.left(90)
            self.end_fill()

        def move_right():
            self.penup()
            self.forward(self.square_size * 2)
            self.pendown()

        for row in range(8):
            for i in range(4):
                self.pendown()
                square()
                move_right()

            self.penup()
            self.goto(x_left, self.ycor() + self.square_size)

            if row % 2 == 0:
                self.forward(self.square_size)    

class Pawn(Chess):
    def __init__(self, piece_color, piece_pos):
        super().__init__()
        self.piece_color = piece_color
        self.piece_pos = piece_pos

    def draw(self):
        self.color(self.piece_color)
        if self.piece_color == "black":
            self.fillcolor("white")
        else:
            self.fillcolor("black")
        dist = 20
        self.begin_fill()
        self.sety(self.ycor() - 10)
        self.circle(10)
        self.end_fill()
        self.sety(self.ycor() + 10)
        self.right(60)
        self.begin_fill()
        for i in range(3):
            self.forward(dist)
            self.right(120)
        self.end_fill()

chess = Chess()
chess.hideturtle()
chess.display_board()

columns = ["a", "b", "c", "d", "e", "f", "g", "h"]

for letter in columns:
    notation = f"{letter}2"
    new_pawn = Pawn("black", coordinate[notation])
    new_pawn.display_piece()
    new_pawn.draw()

window.mainloop()