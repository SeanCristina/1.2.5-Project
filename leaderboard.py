# leaderboard.py

# set the levels of scoring
copper_score = 18
bronze_score = 25
silver_score = 32
gold_score = 45


# return names from the leaderboard file
def get_names(file_name):
    leaderboard_file = open(file_name, "r")
    names = []
    for line in leaderboard_file:
        leader_name = ""
        index = 0
        # TODO 1: Use a while loop to read the name until the comma
        while(line[index] != ","):
            leader_name = leader_name + line[index]
            index = index + 1
        # TODO 2: Add the player name to the names list
        names.append(leader_name)
    
    leaderboard_file.close()
    # TODO 6: Return the names list
    return names

# return scores from the leaderboard file
def get_scores(file_name):
    leaderboard_file = open(file_name, "r")
    scores = []
    for line in leaderboard_file:
        leader_score = ""    
        index = 0
        # TODO 3: Use a while loop to index beyond the comma
        while(line[index] != ","):
            index = index + 1
        index = index + 1 # move past the actual comma

        # TODO 4: Get the rest of the line (the score)
        while (index < len(line)):
            leader_score = leader_score + line[index]
            index = index + 1

        # TODO 5: Add the score to the list (converted to an int)
        scores.append(int(leader_score))
   
    leaderboard_file.close()
    # TODO 7: Return the scores list
    return scores

# update leaderboard by inserting the current player and score at the correct position
def update_leaderboard(file_name, leader_names, leader_scores, player_name, player_score):
    index = 0
    # TODO 8 & 9: Find the correct position for the new score
    while (index < len(leader_scores)):
        if (player_score >= leader_scores[index]):
            break
        else:
            index = index + 1
    
    # TODO 10: Insert new player and score
    leader_names.insert(index, player_name)
    leader_scores.insert(index, player_score)

    # TODO 11: Keep only top 5 elements
    if (len(leader_names) > 5):
        leader_names.pop()
        leader_scores.pop()
  
    # TODO 12 & 13: Store the updated leaderboard back in the file
    leaderboard_file = open(file_name, "w")
    for i in range(len(leader_names)):
        leaderboard_file.write(leader_names[i] + "," + str(leader_scores[i]) + "\n")
    leaderboard_file.close()

# draw leaderboard and display messages
def draw_leaderboard(high_scorer, leader_names, leader_scores, turtle_object, player_score):
    font_setup = ("Verdana", 20, "normal")
    turtle_object.clear()
    turtle_object.penup()
    turtle_object.goto(-160,100)
    turtle_object.hideturtle()
    turtle_object.down()

    # Display names and scores
    for index in range(len(leader_names)):
        turtle_object.write(str(index + 1) + "\t" + leader_names[index] + "\t" + str(leader_scores[index]), font=font_setup)
        turtle_object.penup()
        turtle_object.goto(-160, int(turtle_object.ycor()) - 50)
        turtle_object.down()
  
    # TODO 14: Display message about making the leaderboard
    turtle_object.penup()
    turtle_object.goto(-160, int(turtle_object.ycor()) - 20)
    if (high_scorer):
        turtle_object.write("Congratulations!\nYou made the leaderboard!!!!!!!!!!!!!!!!!!!!!!!", font=font_setup)
    else:
        turtle_object.write("NO LEADERBOARD FOR YOU YET\n more luck next time !!", font=font_setup)


    # TODO 15: Display medal message
    turtle_object.penup()
    turtle_object.goto(-400, int(turtle_object.ycor()) - 85)
    if (player_score >= gold_score):
        turtle_object.write("Congratulations!! :O \nYou earned a SHINY gold medal!!!!", font=font_setup)
    elif (player_score >= silver_score):
        turtle_object.write("Great Job! You earned a silver medal!", font=font_setup)
    elif (player_score >= bronze_score):
        turtle_object.write("You did great! You earned a bronze medal!", font=font_setup)
    elif (player_score >= copper_score):
        turtle_object.write("You did middling. Here's a copper medal for the road.", font=font_setup)
    elif (player_score <= copper_score):
        turtle_object.write("You did terrible. Score a bit more and get a copper medallion!", font=font_setup)