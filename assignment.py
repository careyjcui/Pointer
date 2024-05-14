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

# text variables
font = pygame.font.SysFont("Times New Roman", 32)
largeFont = pygame.font.SysFont("Times New Roman", 64)
titleText = largeFont.render("Pointer", 1, "black")
titleRect = titleText.get_rect(midtop = (640, 100))
playText = font.render("Play", 1, "black")
playRect = playText.get_rect(midtop = (640, 300))
instructionsText = font.render("How to play", 1, "black")
instructionsRect = instructionsText.get_rect(midtop = (640, 400))
loseText = largeFont.render("Game Over", 1, "black")
loseRect = loseText.get_rect(midtop = (640, 50))
restartText = font.render("Restart", 1, "black")
restartRect = restartText.get_rect(midtop = (640, 600))
returnText = font.render("Return", 1, "black")
returnRect = returnText.get_rect(midtop = (640, 650))

# game variables
score = 0
lives = 10
gameState = "start"

# circle variables
circleRadius = 50
circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]
discoveredCirclePos = [-50, -50]

# arrow variables
arrowsPos = [[320, 240], [640, 240], [960, 240], [320, 480], [640, 480], [960, 480]]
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
            if gameState == "normal":
                # collision detection between cursor and hidden circle
                if math.sqrt((mousePos[0] - circlePos[0]) ** 2 + (mousePos[1] - circlePos[1]) ** 2) <= circleRadius:
                    discoveredCirclePos = circlePos
                    circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]
                    score += 1
                else:
                    lives -= 1

            elif gameState == "start":
                # collision detection between cursor and play button
                if playRect.collidepoint(mousePos):
                    gameState = "normal"
                # collision detection between cursor and instructions button
                if instructionsRect.collidepoint(mousePos):
                    gameState = "instructions"

            elif gameState == "instructions":
                # collision detection between cursor and return button
                if returnRect.collidepoint(mousePos):
                    gameState = "start"
            
            elif gameState == "lose":
                # collision detection between cursor and restart button
                if restartRect.collidepoint(mousePos):
                    gameState = "normal"
                # collision detection between cursor and return button
                if returnRect.collidepoint(mousePos):
                    gameState = "start"

    # check game state
    if gameState == "normal":
        # game logic
        # rotate the arrows
        for i in range(6):
            rotatedArrowsSurfaces[i] = pygame.transform.rotate(baseArrowSurface, -(math.degrees(math.atan2(circlePos[1] - (arrowsPos[i][1]), circlePos[0] - (arrowsPos[i][0]))) + 90))

        # lose condition
        if lives == 0:
            loseSound.play()
            gameState = "lose"

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("purple")

        # draw game elements
        # draw the arrows
        for i in range(6):
            screen.blit(rotatedArrowsSurfaces[i], (arrowsPos[i][0] - 75 / 2, arrowsPos[i][1] - 75 / 2))
        pygame.draw.circle(screen, "red", discoveredCirclePos, circleRadius)
        # pygame.draw.circle(screen, "orange", circlePos, circleRadius)
        # display score and lives
        scoreText = font.render(f"Score: {score}", 1, "black")
        screen.blit(scoreText, (1100, 50))
        livesText = font.render(f"Lives: {lives}", 1, "black")
        screen.blit(livesText, (50, 50))

    elif gameState == "start":
        screen.fill("purple")
        screen.blit(titleText, titleRect)
        screen.blit(playText, playRect)
        screen.blit(instructionsText, instructionsRect)

    elif gameState == "instructions":
        screen.fill("purple")
        screen.blit(returnText, returnRect)

    elif gameState == "lose":
        screen.blit(loseText, loseRect)
        screen.blit(restartText, restartRect)
        screen.blit(returnText, returnRect)
        # reset game variables
        score = 0
        lives = 10
        circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]
        discoveredCirclePos = [-50, -50]

    # flip() the display
    pygame.display.flip()

    clock.tick(60) # limits FPS to 60

pygame.quit()