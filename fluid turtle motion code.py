import turtle

# --- Configuration ---
STEP_SIZE = 5
MOVE_ANGLE = 10
DELAY = 10 

# --- Setup Screen and Turtle ---
wn = turtle.Screen()
wn.bgcolor("lightblue")
wn.title("Turtle Real-Time Movement")
wn.setup(width=600, height=600)
wn.tracer(0) 

player = turtle.Turtle()
player.shape("turtle")
player.color("green")
player.penup()

# --- ADDED: Setup Writer Turtle ---
writer = turtle.Turtle()
writer.hideturtle()
writer.penup()
writer.goto(-280, 260) # Position at the top-left corner
writer.color("black")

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
def update_frame():
    for key in keys:
        if key in movements:
            movements[key]()
    
    # --- ADDED: Update Coordinate Display ---
    writer.clear() # Removes the old numbers
    x, y = player.xcor(), player.ycor()
    writer.write(f"X: {x:.1f}  Y: {y:.1f}", font=("Arial", 14, "bold"))
    
    wn.update() 
    wn.ontimer(update_frame, DELAY) 

# --- Bind Keys and Start ---
for key in movements.keys():
    bind_key_actions(key)

wn.listen() 
update_frame() 

turtle.done()