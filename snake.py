import turtle
import time
import random
delay = 0.1

#Start score
score = 0
high_score = 0


#set up screen
#creates the screen
window = turtle.Screen()

window.title("Snake Eat")
window.bgcolor("light green")
window.setup(width=600, height = 600)
window.tracer(0)

#Creates a snake head
s_head = turtle.Turtle()
s_head.speed(0)
s_head.shape("square")
s_head.color("black")
s_head.penup()
s_head.goto(0,0)
s_head.direction = "stop"

#Create snake food 
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)

segments = []

#Creates golden food
gold = turtle.Turtle()
gold.speed(0)
gold.shape("circle")
gold.color("yellow")
gold.penup()
gold.goto(0,200)

#trick golden food
poison = turtle.Turtle()
poison.speed(0)
poison.shape("square")
poison.color("yellow")
poison.penup()
poison.goto(1000,1000)


#Pen
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0 High Score: 0", align="center", font=("Courier", 24, "normal"))
pen.goto(0, 240)
pen.write("Golden apple scores more!!!", align="center", font=("Courier", 20, "normal"))





#Functions
def go_up():
    if s_head.direction != "down": #This does not allow us to go reverse
        s_head.direction = "up"
def go_down():
    if s_head.direction != "up":
        s_head.direction = "down"
def go_left():
    if s_head.direction != "right":
        s_head.direction = "left"
def go_right():
    if s_head.direction != "left":
        s_head.direction = "right"

def move():
    if s_head.direction == "up":
        y = s_head.ycor()
        s_head.sety(y + 20)
    elif s_head.direction == "down":
            y = s_head.ycor()
            s_head.sety(y - 20)
    elif s_head.direction == "right":
            x = s_head.xcor()
            s_head.setx(x + 20)
    elif s_head.direction == "left":
            x = s_head.xcor()
            s_head.setx(x - 20)

#Keyboard 
window.listen()
#Going up
window.onkeypress(go_up, "w")
window.onkeypress(go_up, "Up") #Up arrow
#Going down
window.onkeypress(go_down, "s")
window.onkeypress(go_down, "Down")
#Going left
window.onkeypress(go_left, "a")
window.onkeypress(go_left, "Left")
#Going right
window.onkeypress(go_right, "d")
window.onkeypress(go_right, "Right")




#Main game loop
while True:
    window.update() #Update the screen

    #Boarder collisions
    #Check for hitting the sides of the boarder
    if s_head.xcor() > 290 or s_head.xcor() < -290 or s_head.ycor() > 290 or s_head.ycor() < -290:
        time.sleep(1)
        s_head.goto(0,0)
        s_head.direction = "stop"
        #Hide the segments/Can't erase this is the only way so far
        for segment in segments:
            segment.goto(1000, 1000)
        #Clear the segments list
        segments.clear()
        #hide the trick
        poison.goto(1000, 1000)
        #Reset score
        score = 0
        # Reset the delay 
        delay = 0.1
        pen.clear()
        pen.goto(0, 260)
        pen.write("Score: {} High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
        pen.goto(0, 240)
        pen.write("Golden apple scores more!!!", align="center", font=("Courier", 20, "normal"))
        

    #If touched then the food moved to random
    if s_head.distance(food) < 20:
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        food.goto(x,y)
        #Add a segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("green")
        new_segment.penup()
        segments.append(new_segment)

        #Shorten the delay/speed up the snake
        delay -= 0.001
        #Increase score
        score += 1
        if score > high_score:
            high_score = score
        pen.clear()
        pen.goto(0, 260)
        pen.write("Score: {} High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
        pen.goto(0, 240)
        pen.write("Golden apple scores more!!!", align="center", font=("Courier", 20, "normal"))
        


    #If touched the golden food then it move random
    if s_head.distance(gold) < 20:
        gold.goto(random.randint(-290, 290), random.randint(-290, 290))
        #Shorten the delay/speed up the snake
        delay -= 0.01
        #Increase score
        score += 3
        if score > high_score:
            high_score = score
        pen.clear()
        pen.goto(0, 260)
        pen.write("Score: {} High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
        

    # Move the end segments first 
    for index in range(len(segments) -1, 0, -1):
         x = segments[index - 1].xcor()
         y = segments[index - 1].ycor()
         segments[index].goto(x, y)
    # Follows where the head goes
    if len(segments) > 0:
        x = s_head.xcor()
        y = s_head.ycor()
        segments[0].goto(x,y)

    move()

    #Head collision with the body segments
    for segment in segments:
        if segment.distance(s_head) < 20:
            s_head.goto(0,0)
            s_head.direction = "stop"
            
            #Hide the segments/Can't erase this is the only way so far
            for segment in segments:
                segment.goto(1000, 1000)
            #Clear the segments list
            segments.clear()
            #Reset score
            score = 0

            # Reset the delay 
            delay = 0.1

            #Update score
            pen.clear()
            pen.goto(0, 260)
            pen.write("Score: {} High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))

    if delay < 0.000000001:
        delay = 0.000000001

    #Golden food trick
    if score >= 10 and poison.xcor() > 900:
        poison.goto(random.randint(-290, 290), random.randint(-290, 290))
        pen.goto(0,220)
        pen.write("Be careful about the gold food!", align="center", font=("Courier", 20, "normal"))
    #After the snake hit the gold food
    if score >= 10 and s_head.distance(poison) < 20:
        s_head.goto(0,0)
        s_head.direction = "stop"
                        
        #Hide the segments/Can't erase this is the only way so far
        for segment in segments:
            segment.goto(1000, 1000)
            #Clear the segments list
        segments.clear()
        #Reset score
        score = 0
        # Reset the delay 
        delay = 0.1
        #hide the trick
        poison.goto(1000, 1000)
        #Update score
        pen.clear()
        pen.goto(0, 260)
        pen.write("Score: {} High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))



    time.sleep(delay)

window.mainloop()