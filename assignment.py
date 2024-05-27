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
#I think this project deserves a level XXXXXX because ...
#
#Features Added:
#   ...
#   ...
#   ...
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
gameTitle = largeFont.render("Pointer", 1, "black")
gameTitleRect = gameTitle.get_rect(midtop = (640, 100))
playButton = font.render("Play", 1, "black")
playRect = playButton.get_rect(midtop = (640, 300))
instructionsButton = font.render("How to play", 1, "black")
instructionsRect = instructionsButton.get_rect(midtop = (640, 400))
resetButton = font.render("Reset game", 1, "red")
resetRect = resetButton.get_rect(midtop = (640, 600))
difficultyText = largeFont.render("Select difficulty", 1, "black")
difficultyRect = difficultyText.get_rect(midtop = (640, 100))
normalButton = font.render("Normal", 1, "black")
normalRect = normalButton.get_rect(midtop = (640, 300))
normalText = ["The arrows stay still", "The circle stays still"]
hardButton = font.render("Hard", 1, "black")
hardRect = hardButton.get_rect(midtop = (640, 350))
hardText = ["The arrows rotate", "The circle stays still"]
extremeButton = font.render("Extreme", 1, "black")
extremeRect = extremeButton.get_rect(midtop = (640, 400))
extremeText = ["The arrows stay still", "The circle bounces"]
impossibleButton = font.render("Impossible", 1, "black")
impossibleRect = impossibleButton.get_rect(midtop = (640, 450))
impossibleText = ["The arrows rotate", "The circle bounces"]
instructionsTitle = largeFont.render("How to play", 1, "black")
instructionsTitleRect = instructionsTitle.get_rect(midtop = (640, 100))
instructionsText = ["The goal of this game is to find the hidden circles on the screen.", "You cannot see the circles, only the arrows can.", "Click on the spot where all the arrows are pointing towards to reveal the circle.", "Be careful, if you click on an incorrect location you will lose a life!"]
loseText = largeFont.render("Game Over", 1, "black")
loseRect = loseText.get_rect(midtop = (640, 50))
restartButton = font.render("Restart", 1, "black")
restartRect = restartButton.get_rect(midtop = (640, 600))
returnButton = font.render("Return", 1, "black")
returnRect = returnButton.get_rect(midtop = (640, 650))

# game variables
score = 0
lives = 10
difficulty = 0
gameState = "start"
frameCount = 0
# read highscores from save file
file = open("savefile.txt", "r")
saveData = file.readline().split(" ")
file.close()
highscores = [0, 0, 0, 0]
for i in range(4):
    highscores[i] = int(saveData[i])

# circle variables
circleRadius = 50
circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]
circleSpeed = [random.random() * 2 + 1, random.random() * 2 + 1]
discoveredCirclePos = [-50, -50]
discoveredCircleSpeed = [0, 0]

# arrow variables
arrowsPos = [None for i in range(6)]
baseArrowSurface = pygame.Surface((75, 75))
# draw the arrow on the base surface
pygame.draw.polygon(baseArrowSurface, "purple", [(0, 0), (0, 75), (75 / 2, 0)])
pygame.draw.polygon(baseArrowSurface, "purple", [(75, 0), (75, 75), (75 / 2, 0)])
pygame.draw.polygon(baseArrowSurface, "purple", [(0, 75), (75, 75), (75 / 2, 50)])
rotatedArrowsSurfaces = [None for i in range(6)]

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
                    discoveredCirclePos = circlePos
                    discoveredCircleSpeed = circleSpeed
                    circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]
                    circleSpeed = [random.random() * 2 + 1, random.random() * 2 + 1]
                    score += 1
                else:
                    lives -= 1

            elif gameState == "start":
                # collision detection between cursor and play button
                if playRect.collidepoint(mousePos):
                    gameState = "difficulty"
                # collision detection between cursor and instructions button
                if instructionsRect.collidepoint(mousePos):
                    gameState = "instructions"
                # collision detection between cursor and reset button
                if resetRect.collidepoint(mousePos):
                    highscores = [0, 0, 0, 0]

            elif gameState == "difficulty":
                # collision detection between cursor and normal button
                if normalRect.collidepoint(mousePos):
                    gameState = "game"
                    difficulty = 0
                    arrowsPos = [[320, 240], [640, 240], [960, 240], [320, 480], [640, 480], [960, 480]]
                # collision detection between cursor and hard button
                if hardRect.collidepoint(mousePos):
                    gameState = "game"
                    difficulty = 1
                # collision detection between cursor and extreme button
                if extremeRect.collidepoint(mousePos):
                    gameState = "game"
                    difficulty = 2
                    arrowsPos = [[320, 240], [640, 240], [960, 240], [320, 480], [640, 480], [960, 480]]
                # collision detection between cursor and impossible button
                if impossibleRect.collidepoint(mousePos):
                    gameState = "game"
                    difficulty = 3
                # collision detection between cursor and return button
                if returnRect.collidepoint(mousePos):
                    gameState = "start"

            elif gameState == "instructions":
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

        # rotate the arrows
        for i in range(6):
            rotatedArrowsSurfaces[i] = pygame.transform.rotate(baseArrowSurface, -(math.degrees(math.atan2(circlePos[1] - arrowsPos[i][1], circlePos[0] - arrowsPos[i][0])) + 90))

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
            angle = math.degrees(math.atan2(circlePos[1] - arrowsPos[i][1], circlePos[0] - arrowsPos[i][0]))
            pygame.draw.polygon(screen, "black", [(arrowsPos[i][0] + math.cos(math.radians(angle + 135)) * 75 / 2 * math.sqrt(2), arrowsPos[i][1] + math.sin(math.radians(angle + 135)) * 75 / 2 * math.sqrt(2)), (arrowsPos[i][0] + math.cos(math.radians(angle)) * 75 / 2, arrowsPos[i][1] + math.sin(math.radians(angle)) * 75 / 2), (arrowsPos[i][0] + math.cos(math.radians(angle + 225)) * 75 / 2 * math.sqrt(2), arrowsPos[i][1] + math.sin(math.radians(angle + 225)) * 75 / 2 * math.sqrt(2)), (arrowsPos[i][0] + math.cos(math.radians(angle + 180)) * 25 / 2, arrowsPos[i][1] + math.sin(math.radians(angle + 180)) * 25 / 2)])
        pygame.draw.circle(screen, "red", discoveredCirclePos, circleRadius)
        # pygame.draw.circle(screen, "orange", circlePos, circleRadius)
        for i in range(6):
            pygame.draw.line(screen, "blue", arrowsPos[i], circlePos)
        # display score and lives
        scoreText = font.render(f"Score: {score}", 1, "black")
        screen.blit(scoreText, (1100, 50))
        livesText = font.render(f"Lives: {lives}", 1, "black")
        screen.blit(livesText, (50, 50))

    elif gameState == "start":
        screen.fill("purple")
        # draw game elements
        screen.blit(gameTitle, gameTitleRect)
        screen.blit(playButton, playRect)
        screen.blit(instructionsButton, instructionsRect)
        screen.blit(resetButton, resetRect)

    elif gameState == "difficulty":
        mousePos = pygame.mouse.get_pos()
        screen.fill("purple")
        # draw game elements
        screen.blit(difficultyText, difficultyRect)
        screen.blit(normalButton, normalRect)
        screen.blit(hardButton, hardRect)
        screen.blit(extremeButton, extremeRect)
        screen.blit(impossibleButton, impossibleRect)
        screen.blit(returnButton, returnRect)
        # display normal difficulty information
        if normalRect.collidepoint(mousePos):
            for i in range(len(normalText)):
                description = font.render(normalText[i], 1, "black")
                screen.blit(description, (100, 300 + 50 * i))
            highscore = font.render(f"Highscore: {highscores[0]}", 1, "black")
            screen.blit(highscore, (100, 450))
        # display hard difficulty information
        if hardRect.collidepoint(mousePos):
            for i in range(len(hardText)):
                description = font.render(hardText[i], 1, "black")
                screen.blit(description, (100, 300 + 50 * i))
            highscore = font.render(f"Highscore: {highscores[1]}", 1, "black")
            screen.blit(highscore, (100, 450))
        # display extreme difficulty information
        if extremeRect.collidepoint(mousePos):
            for i in range(len(extremeText)):
                description = font.render(extremeText[i], 1, "black")
                screen.blit(description, (100, 300 + 50 * i))
            highscore = font.render(f"Highscore: {highscores[2]}", 1, "black")
            screen.blit(highscore, (100, 450))
        # display impossible difficulty information
        if impossibleRect.collidepoint(mousePos):
            for i in range(len(impossibleText)):
                description = font.render(impossibleText[i], 1, "black")
                screen.blit(description, (100, 300 + 50 * i))
            highscore = font.render(f"Highscore: {highscores[3]}", 1, "black")
            screen.blit(highscore, (100, 450))

    elif gameState == "instructions":
        screen.fill("purple")
        # display instructions
        screen.blit(instructionsTitle, instructionsTitleRect)
        # render the instructions by line
        for i in range(len(instructionsText)):
            instructions = font.render(instructionsText[i], 1, "black")
            screen.blit(instructions, (100, 300 + 50 * i))
        screen.blit(returnButton, returnRect)

    elif gameState == "lose":
        # draw game elements
        screen.blit(loseText, loseRect)
        screen.blit(restartButton, restartRect)
        screen.blit(returnButton, returnRect)
        # update highscore
        if score > highscores[difficulty]:
            highscores[difficulty] = score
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

    clock.tick(60) # limits FPS to 60

pygame.quit()

# write highscores to save file
file = open("savefile.txt", "w")
file.write(f"{highscores[0]} {highscores[1]} {highscores[2]} {highscores[3]}")
file.close()