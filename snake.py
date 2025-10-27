import turtle
import time
import random     #creating scoreboard

delay=0.1

score = 0
high_score=0

segments = []    

pen = turtle.Turtle()
pen.penup()
pen.speed(0)
pen.color("white")
pen.hideturtle()
pen.goto(0,260)
pen.write("score:0 High Score:0", align="center", font=("courier", 24, "normal"))

wn = turtle.Screen()
wn.bgcolor("black")
wn.setup(height=600, width=600)
wn.title("N@VANEETH AGAIN")
wn.tracer(0)

head = turtle.Turtle()
head.color("white")
head.shape("square")
head.penup()                                                    
head.goto(0,0)
head.direction="stop"

food = turtle.Turtle()
food.color("red")
food.shape("circle")
food.penup()
food.goto(0,100)

def go_up():
       if head.direction !="down":
        head.direction = "up"
def go_down():
      if head.direction !="up":
        head.direction = "down"
def go_left():
      if head.direction !="right":
        head.direction = "left"
def go_right():
      if head.direction !="left":
        head.direction = "right"


def move():
    if head.direction =="up":
        y=head.ycor()
        head.sety(y+20)
    if head.direction =="down":
        y=head.ycor()
        head.sety(y-20)
    if head.direction =="left":
        x=head.xcor()
        head.setx(x-20)
    if head.direction =="right":
        x=head.xcor()
        head.setx(x+20)

wn.listen()
wn.onkeypress(go_up,"w")
wn.onkeypress(go_down,"s")
wn.onkeypress(go_left,"a")
wn.onkeypress(go_right,"d")

def re_game():
    for segment in segments:
        segment.goto(1000,1000)
    
    segments.clear()
    head.goto(0,0)
    head.direction="stop"



while True:
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        re_game()

        #reset score
        score = 0
        #update score display
        pen.clear()
        pen.write("Score:{} High score:{}".format(score, high_score), align="center", font=("courier", 24, "normal"))   

    if head.distance(food)<20:
        x=random.randint(-290,290)
        y=random.randint(-290,290)
        food.goto(x,y)

        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)

        #shorten the delay
        delay -= 0.001

        #increase the score
        score += 10   #score = score+10

    if score>high_score:
        high_score = score
    pen.clear()
    pen.write("Score:{} High score:{}".format(score, high_score), align="center", font=("courier", 24, "normal"))   
    for index in range(len(segments)-1,0,-1):
        x=segments[index-1].xcor()
        y=segments[index-1].ycor()
        segments[index].goto(x,y)
        

    if len(segments)>0:
        x=head.xcor()
        y=head.ycor()    
        segments[0].goto(x,y)
    move()
    for segment in segments:
        if segment.distance(head)<20:         
            time.sleep(1)
            head.goto(0,0)
            head.direction="stop"
            score = 0

           #reset delay
            delay = 0.1
            pen.clear()
            pen.write("Score:{} High score:{}".format(score, high_score), align="center", font=("courier", 24, "normal"))   

            re_game()
    time.sleep(delay)
    wn.update()

