import turtle
import random as rand
import leaderboard as lb # Ensure leaderboard.py is in the same folder

# --- Configuration ---
STEP_SIZE = 5
MOVE_ANGLE = 10
DELAY = 10 
score = 0
timer = 15
timer_up = False
leaderboard_file_name = "leaderboard.txt"
player_name = turtle.textinput("Turtle Nav", "Enter your name:")

# --- Setup Screen ---
wn = turtle.Screen()
wn.bgcolor("lightblue")
wn.title("Turtle Navigation Game")
wn.setup(width=600, height=600)
wn.tracer(0) 

# --- Setup Turtles ---
player = turtle.Turtle()
player.shape("turtle")
player.color("green")
player.penup()

spot = turtle.Turtle()
spot.shape("circle")
spot.color("pink")
spot.shapesize(3)
spot.penup()

# Writers for UI
writer = turtle.Turtle() # For coordinates and Score
writer.hideturtle()
writer.penup()

counter = turtle.Turtle() # For Timer and Leaderboard
counter.hideturtle()
counter.penup()

retry_button = turtle.Turtle() # For Retry text
retry_button.hideturtle()
retry_button.penup()

# --- Game Functions ---

def change_position():
    """Moves the pink spot to a random location."""
    new_x = rand.randint(-250, 250)
    new_y = rand.randint(-250, 250)
    spot.goto(new_x, new_y)

def manage_leaderboard():
    """Logic to handle endgame leaderboard."""
    global score
    names_list = lb.get_names(leaderboard_file_name)
    scores_list = lb.get_scores(leaderboard_file_name)

    if len(scores_list) < 5 or score > scores_list[-1]:
        lb.update_leaderboard(leaderboard_file_name, names_list, scores_list, player_name, score)
        lb.draw_leaderboard(True, names_list, scores_list, counter, score)
    else:
        lb.draw_leaderboard(False, names_list, scores_list, counter, score)
    
    # Show Retry Text
    retry_button.goto(0, -230)
    retry_button.write("CLICK HERE TO RETRY", align="center", font=("Arial", 16, "bold"))
    retry_button.onclick(restart_game)

def restart_game(x, y):
    global score, timer, timer_up
    if timer_up:
        score, timer, timer_up = 0, 15, False
        spot.showturtle()
        player.goto(0,0)
        counter.clear()
        retry_button.clear()
        countdown()

def countdown():
    global timer, timer_up
    if timer > 0:
        timer -= 1
        # We don't need a separate ontimer here because update_frame handles the loop
    else:
        timer_up = True
        spot.hideturtle()
        manage_leaderboard()

# --- Key Tracking ---
keys = set()
movements = {
    "Up": lambda: player.forward(STEP_SIZE),
    "Down": lambda: player.backward(STEP_SIZE),
    "Left": lambda: player.left(MOVE_ANGLE),
    "Right": lambda: player.right(MOVE_ANGLE),
}

def bind_key_actions(key):
    wn.onkeypress(lambda: keys.add(key), key)
    wn.onkeyrelease(lambda: keys.remove(key), key)

# --- Main Game Loop ---
timer_tick = 0

def update_frame():
    global score, timer_up, timer_tick
    
    if not timer_up:
        # Handle Movement
        for key in keys:
            if key in movements:
                movements[key]()
        
        # --- COLLISION DETECTION ---
        # 30 pixels is roughly the radius of the spot
        if player.distance(spot) < 35:
            score += 1
            change_position()
            # Add the shrinking/speedup logic here if you want!
            spot.shapesize(max(0.5, 3 - (score * 0.1))) 

        # Handle Timer (updates once per second based on DELAY)
        timer_tick += DELAY
        if timer_tick >= 1000:
            countdown()
            timer_tick = 0

        # Update UI
        writer.clear()
        writer.goto(-280, 260)
        writer.write(f"Score: {score}  Time: {timer}", font=("Arial", 14, "bold"))
        writer.goto(-280, 240)
        writer.write(f"X: {player.xcor():.0f} Y: {player.ycor():.0f}", font=("Arial", 10, "italic"))

    wn.update() 
    wn.ontimer(update_frame, DELAY) 

# Start Game
for key in movements.keys():
    bind_key_actions(key)

wn.listen() 
change_position()
update_frame() 
turtle.done()