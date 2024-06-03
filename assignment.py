#-----------------------------------------------------------------------------
# Name:        Pointer.
# Purpose:     This is a puzzle game in which the player needs to find a hidden circle on the screen.
#              There are arrows on the screen which all point to the circle.
#              The goal is to trace the direction of the arrows in order to accurately locate the hidden circle.
#
# Author:      Carey Cui
# Created:     07-May-2024
# Updated:     
#-----------------------------------------------------------------------------
#I think this project deserves a level 4+ because I met all project expectations and added extra features
#
#Features Added:
#   Perfect rotation of arrows to point to the hidden circle using sine, cosine, and inverse tangent functions (the built-in pygame.transform.rotate function did not work so I had to make my own)
#   Accurate collision detection between cursor and various game elements, such as circle and buttons
#   Display score and lives while playing
#   Player gains double points if they click inside the inner half of the hidden circle
#   Infinitely looping background music and game over sound effect
#   4 difficulty levels with different arrows and circle movement conditions
#   A highscore for each difficulty that is saved even after the user closes the game
#-----------------------------------------------------------------------------
import pygame, random, math

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

# music and sounds
pygame.mixer.init()
music = pygame.mixer.Sound("Assets/background music.mp3")
music.play(-1)
loseSound = pygame.mixer.Sound("Assets/lose.mp3")

# texts and buttons
font = pygame.font.SysFont("Times New Roman", 32)
largeFont = pygame.font.SysFont("Times New Roman", 64)

gameTitle = largeFont.render("Pointer.", 1, "black")
gameTitleRect = gameTitle.get_rect(midtop = (640, 100))

playButton = font.render("Play", 1, "black")
playRect = playButton.get_rect(midtop = (640, 300))

instructionsButton = font.render("How to play", 1, "black")
instructionsRect = instructionsButton.get_rect(midtop = (640, 400))

creditsButton = font.render("Credits", 1, "black")
creditsRect = creditsButton.get_rect(midtop = (640, 500))

resetButton = font.render("Reset game", 1, "red")
resetRect = resetButton.get_rect(midtop = (640, 600))

difficultyText = largeFont.render("Select difficulty", 1, "black")
difficultyRect = difficultyText.get_rect(midtop = (640, 100))

difficultyButtons = [font.render("Normal", 1, "black"), font.render("Hard", 1, "black"), font.render("Extreme", 1, "black"), font.render("Impossible", 1, "black")]
difficultyButtonsRects = [difficultyButtons[i].get_rect(midtop = (640, 300 + 50 * i)) for i in range(len(difficultyButtons))]
difficultyDescriptions = [["The arrows stay still", "The circle stays still"], ["The arrows rotate", "The circle stays still"], ["The arrows stay still", "The circle bounces"], ["The arrows rotate", "The circle bounces"]]

instructionsTitle = largeFont.render("How to play", 1, "black")
instructionsTitleRect = instructionsTitle.get_rect(midtop = (640, 100))
instructionsText = ["The goal of this game is to find the hidden circles on the screen.", "You cannot see the circles, only the arrows can.", "Click on the spot where all the arrows are pointing towards to reveal the circle.", "Click on the bullseye to get more points!", "Be careful, if you click on an incorrect location you will lose a life!", "The last circle you found will be shown."]

creditsTitle = largeFont.render("Credits", 1, "black")
creditsTitleRect = creditsTitle.get_rect(midtop = (640, 100))
creditsText = ["Programmer: Carey Cui", "Advisor: Charlie Qiu", "Music: Dusty Dots from TwoDots OST by Upright T-Rex Music", "Sound effect: GTA V Wasted", "Inspired by: Point. made by Qookie Games", "Thank you for playing!"]

loseText = largeFont.render("Game Over", 1, "black")
loseRect = loseText.get_rect(midtop = (640, 50))

restartButton = font.render("Restart", 1, "black")
restartRect = restartButton.get_rect(midtop = (640, 550))

returnButton = font.render("Return", 1, "black")
returnRect = returnButton.get_rect(midtop = (640, 650))

# game variables
score = 0
lives = 10
difficulty = 0
gameState = "start"
frameCount = 0
# read highscores from save file
with open("savefile.txt", "r") as file:
    highscores = [int(highscore) for highscore in file.readline().split(" ")]

# circle variables
circleRadius = 50
circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]
circleSpeed = [random.random() * 2 + 1, random.random() * 2 + 1]
discoveredCirclePos = [-50, -50]
discoveredCircleSpeed = [0, 0]

# arrow variables
arrowsPos = [None for i in range(6)]

def save(data):
    '''
    Saves the specified data to the file named "savefile.txt"

    Parameters
    ----------
    data: string
        The string to be written to the save file.

    Returns
    -------
    None
    '''
    with open("savefile.txt", "w") as file:
        file.write(data)

def drawText(text, highscore = None, **kwargs):
    '''
    Blits the list of strings, and a highscore if provided, onto the screen
    
    Each string in the list will take one line. The topleft corner of the first line is at (100, 300), and each new line is 50 pixels below the previous line. If the function is called with a second parameter, it will be displayed on the screen at (100, 450) as a separate line

    Parameters
    ----------
    text: list[string]
        The list of strings to be displayed on the screen as a block of text.
    highscore: int, optional
        An optional highscore to be displayed on the screen.

    Returns
    -------
    None
    '''
    [screen.blit(font.render(text[i], 1, "black"), (100, 300 + 50 * i)) for i in range(len(text))]
    if highscore != None:
        screen.blit(font.render(f"Highscore: {highscore}", 1, "black"), (100, 450))
        
# main loop
while running:
    # poll for events
    for event in pygame.event.get():
        # if the user clicked the exit button
        if event.type == pygame.QUIT:
            running = False
        
        # if the user clicked on a mouse button
        if event.type == pygame.MOUSEBUTTONDOWN:
            mousePos = pygame.mouse.get_pos()

            # check game state
            if gameState == "game":
                # collision detection between cursor and hidden circle
                if math.sqrt((mousePos[0] - circlePos[0]) ** 2 + (mousePos[1] - circlePos[1]) ** 2) <= circleRadius:
                    if math.sqrt((mousePos[0] - circlePos[0]) ** 2 + (mousePos[1] - circlePos[1]) ** 2) <= circleRadius / 2:
                        score += 2
                    else:
                        score += 1
                    discoveredCirclePos = circlePos
                    discoveredCircleSpeed = circleSpeed
                    circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]
                    circleSpeed = [random.random() * 2 + 1, random.random() * 2 + 1]
                else:
                    lives -= 1

            elif gameState == "start":
                # collision detection between cursor and play button
                if playRect.collidepoint(mousePos):
                    gameState = "difficulty"
                # collision detection between cursor and instructions button
                if instructionsRect.collidepoint(mousePos):
                    gameState = "instructions"
                # collision detection between cursor and credits button
                if creditsRect.collidepoint(mousePos):
                    gameState = "credits"
                # collision detection between cursor and reset button
                if resetRect.collidepoint(mousePos):
                    highscores = [0, 0, 0, 0]
                    # write highscores to save file
                    save(f"{highscores[0]} {highscores[1]} {highscores[2]} {highscores[3]}")

            elif gameState == "difficulty":
                # collision detection between cursor and difficulty buttons
                for i in range(4):
                    # check each button against cursor position
                    if difficultyButtonsRects[i].collidepoint(mousePos):
                        gameState = "game"
                        difficulty = i
                        arrowsPos = [[320, 240], [640, 240], [960, 240], [320, 480], [640, 480], [960, 480]]
                # collision detection between cursor and return button
                if returnRect.collidepoint(mousePos):
                    gameState = "start"

            elif gameState == "instructions" or gameState == "credits":
                # collision detection between cursor and return button
                if returnRect.collidepoint(mousePos):
                    gameState = "start"
            
            elif gameState == "lose":
                # collision detection between cursor and restart button
                if restartRect.collidepoint(mousePos):
                    gameState = "game"
                # collision detection between cursor and return button
                if returnRect.collidepoint(mousePos):
                    gameState = "start"

    # check game state
    if gameState == "game":
        # game logic
        # move the circles
        if difficulty == 2 or difficulty == 3:
            # move the hidden and discovered circles
            circlePos[0] += circleSpeed[0]
            circlePos[1] += circleSpeed[1]
            discoveredCirclePos[0] += discoveredCircleSpeed[0]
            discoveredCirclePos[1] += discoveredCircleSpeed[1]

            # bounce the circles off the edge
            if circlePos[0] < circleRadius or circlePos[0] > 1280 - circleRadius:
                circleSpeed[0] *= -1
            if circlePos[1] < circleRadius or circlePos[1] > 720 - circleRadius:
                circleSpeed[1] *= -1
            if discoveredCirclePos[0] < circleRadius or discoveredCirclePos[0] > 1280 - circleRadius:
                discoveredCircleSpeed[0] *= -1
            if discoveredCirclePos[1] < circleRadius or discoveredCirclePos[1] > 720 - circleRadius:
                discoveredCircleSpeed[1] *= -1

        # move the arrows
        if difficulty == 1 or difficulty == 3:
            for i in range(6):
                arrowsPos[i] = [640 + math.cos(math.radians(frameCount / 2 + i * 60)) * 250, 360 + math.sin(math.radians(frameCount / 2 + i * 60)) * 250]

        # lose condition
        if lives == 0:
            loseSound.play()
            gameState = "lose"

        # increment frame counter
        frameCount += 1

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("purple")

        # draw game elements
        # draw the arrows
        for i in range(6):
            angle = math.atan2(circlePos[1] - arrowsPos[i][1], circlePos[0] - arrowsPos[i][0])
            pygame.draw.polygon(screen, "black", [(arrowsPos[i][0] + math.cos(angle + 3 * math.pi / 4) * 75 / 2 * math.sqrt(2), arrowsPos[i][1] + math.sin(angle + 3 * math.pi / 4) * 75 / 2 * math.sqrt(2)), (arrowsPos[i][0] + math.cos(angle) * 75 / 2, arrowsPos[i][1] + math.sin(angle) * 75 / 2), (arrowsPos[i][0] + math.cos(angle + 5 * math.pi / 4) * 75 / 2 * math.sqrt(2), arrowsPos[i][1] + math.sin(angle + 5 * math.pi / 4) * 75 / 2 * math.sqrt(2)), (arrowsPos[i][0] + math.cos(angle + math.pi) * 25 / 2, arrowsPos[i][1] + math.sin(angle + math.pi) * 25 / 2)])
        pygame.draw.circle(screen, "red", discoveredCirclePos, circleRadius)
        pygame.draw.circle(screen, "orange", discoveredCirclePos, circleRadius / 2)
        # display score and lives
        screen.blit(font.render(f"Score: {score}", 1, "black"), (1100, 50))
        screen.blit(font.render(f"Lives: {lives}", 1, "black"), (50, 50))

    elif gameState == "start":
        screen.fill("purple")
        # draw game elements
        screen.blit(gameTitle, gameTitleRect)
        screen.blit(playButton, playRect)
        screen.blit(instructionsButton, instructionsRect)
        screen.blit(creditsButton, creditsRect)
        screen.blit(resetButton, resetRect)

    elif gameState == "difficulty":
        mousePos = pygame.mouse.get_pos()
        screen.fill("purple")
        # draw game elements
        screen.blit(difficultyText, difficultyRect)
        # draw difficulty buttons and display difficulty descriptions
        for i in range(4):
            screen.blit(difficultyButtons[i], difficultyButtonsRects[i])
            # check each button against cursor position
            if difficultyButtonsRects[i].collidepoint(mousePos):
                drawText(difficultyDescriptions[i], highscore = highscores[i])
        screen.blit(returnButton, returnRect)

    elif gameState == "instructions":
        screen.fill("purple")
        # display instructions
        screen.blit(instructionsTitle, instructionsTitleRect)
        # render the instructions by line
        drawText(instructionsText)
        screen.blit(returnButton, returnRect)

    elif gameState == "credits":
        screen.fill("purple")
        # display credits
        screen.blit(creditsTitle, creditsTitleRect)
        # render the credits by line
        drawText(creditsText)
        screen.blit(returnButton, returnRect)

    elif gameState == "lose":
        # draw game elements
        screen.blit(loseText, loseRect)
        screen.blit(restartButton, restartRect)
        screen.blit(returnButton, returnRect)
        # update highscore
        if score > highscores[difficulty]:
            highscores[difficulty] = score
            # write highscores to save file
            save(f"{highscores[0]} {highscores[1]} {highscores[2]} {highscores[3]}")
        # reset game variables
        score = 0
        lives = 10
        frameCount = 0
        circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]
        circleSpeed = [random.random() * 2 + 1, random.random() * 2 + 1]
        discoveredCirclePos = [-50, -50]
        discoveredCircleSpeed = [0, 0]

    # flip() the display
    pygame.display.flip()

    # limits FPS to 60
    clock.tick(60)

pygame.quit()