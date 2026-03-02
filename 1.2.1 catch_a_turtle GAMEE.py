# a121_catch_a_turtle.py
#-----import statements-----
import turtle as trtl
import random as rand
import time
import leaderboard as lb

score = 1 
timer = 3
counter_interval = 1000   #1000 represents 1 second
timer_up = False

#-----game configuration----
min_x = -400
max_x = 400

min_y = -300
max_y = 300

# leaderboard variables
leaderboard_file_name = "leaderboard.txt"
player_name = trtl.textinput("Welcome to: The Insane Lock-In And No Distractions Game", "OH hI! Welcome to my gaaame! Enter your name in the box Beelow!!")


#-----initialize turtle + font-----
font_setup = ("Arial", 20, "normal")
spot = trtl.Turtle()
spot.shape("circle")
spot.speed(4)
spot.color("blue")
spot.shapesize(3.5)
spot.penup()

#-----score writer-----
score_writer = trtl.Turtle()
score_writer.penup()
score_writer.hideturtle()
score_writer.goto(400, 300)
score_writer.pendown()

#-----countdown writer-----
counter =  trtl.Turtle()
counter.penup()
counter.hideturtle()
counter.goto(-400, 300)
counter.pendown()


#-----game functions--------
def change_position():
    # List of possible colors
    colors = ["red", "blue", "green", "orange", "purple", "gold", "cyan", "magenta"]
    
    # Pick one at random
    new_color = rand.choice(colors)
    spot.color(new_color)
    
    # Move to random spot (keeping your existing logic)
    new_xpos = rand.randint(min_x, max_x)
    new_ypos = rand.randint(min_y, max_y)
    spot.goto(new_xpos, new_ypos)

def update_score():
  global score # gives this function access to the score that was created above
  score += 1
  print(score)

def spot_clicked(x, y):
   change_position()
   score_writer.clear()
   score_writer.write(score, font=font_setup)
   update_score()

def restart_game(x, y):
    global score, timer, timer_up
    if timer_up:
        score = 0
        timer = 5
        timer_up = False
        
        # Reset the turtle size to 3
        spot.shapesize(3.5) 
        spot.speed(3.5)
        
        counter.clear()
        score_writer.clear()
        retry_button.hideturtle()
        retry_button.clear()
        
        spot.showturtle()
        score_writer.write("Score: 0", font=font_setup)
        countdown()

#-----retry button-----
retry_button = trtl.Turtle()
retry_button.hideturtle()
retry_button.penup()
retry_button.fillcolor("white")
retry_button.shape("square")
retry_button.shapesize(1, 1) # Makes it look like a rectangular button
retry_button.goto(0, -200)   # Place it near the bottom

def reset_scores():
    lb.clear_leaderboard(leaderboard_file_name)


# manages the leaderboard for top 5 scorers
def manage_leaderboard():
    global score
    # 1. You MUST define these variables by calling the functions from 'lb'
    names_list = lb.get_names(leaderboard_file_name)
    scores_list = lb.get_scores(leaderboard_file_name)

    # 2. Now you can use 'scores_list' because you defined it above!
    if len(scores_list) < 5 or score > scores_list[-1]:
        lb.update_leaderboard(leaderboard_file_name, names_list, scores_list, player_name, score)
        lb.draw_leaderboard(True, names_list, scores_list, counter, score)
    else:
        lb.draw_leaderboard(False, names_list, scores_list, counter, score)
# After drawing the leaderboard, show the retry button
    retry_button.goto(0, -200)
    retry_button.showturtle()
    # Write "RETRY" on top of the button
    retry_button.write("RETRY??????????    .", align="right", font=("Arial", 15, "bold"))
    
    # Tell the button to run the restart function when clicked
    retry_button.onclick(restart_game)

#-----timer functions-----
def countdown():
  global timer, timer_up
  counter.clear()
  if timer <= 0:
    counter.write("Time's Up!!!!", font=font_setup)
    timer_up = True
    spot.hideturtle()
    manage_leaderboard()
  else:
    counter.write("Timer: " + str(timer), font=font_setup)
    timer -= 1
    counter.getscreen().ontimer(countdown, counter_interval) 

#-----timer up function-----
def spot_clicked(x, y):
    global timer_up
    if not timer_up:
        update_score()
        change_position()
        
        # --- Shrinking Logic ---
        current_size = spot.shapesize()[0] 
        if current_size > 0.7:
            spot.shapesize(current_size - 0.1)
            
        # --- Speeding Up Logic (Fixed) ---
        current_speed = spot.speed() # Removed the [0]
        if current_speed < 10:       # 10 is the maximum speed
            spot.speed(current_speed + 0.3) # Speed works best with integers
            
        score_writer.clear()
        score_writer.write("Score: " + str(score), font=font_setup)
    else:
        spot.hideturtle()

#-----------------events----------------
wn = trtl.Screen()
spot.onclick(spot_clicked)
wn.ontimer(countdown, counter_interval) 
wn.mainloop()
wn.onkeypress(reset_scores, "c") # Press 'c' to clear the board

wn.listen()