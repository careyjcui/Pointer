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

# text variables
font = pygame.font.SysFont("Times New Roman", 32)

# game variables
score = 0
lives = 10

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
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mousePos = pygame.mouse.get_pos()
            # collision detection between cursor and hidden circle
            if math.sqrt((mousePos[0] - circlePos[0]) ** 2 + (mousePos[1] - circlePos[1]) ** 2) <= circleRadius:
                discoveredCirclePos = circlePos
                circlePos = [random.randint(circleRadius, 1280 - circleRadius), random.randint(circleRadius, 720 - circleRadius)]
                score += 1
            else:
                lives -= 1

    # game logic
    # rotate the arrows
    for i in range(6):
        rotatedArrowsSurfaces[i] = pygame.transform.rotate(baseArrowSurface, -(math.degrees(math.atan2(circlePos[1] - (arrowsPos[i][1]), circlePos[0] - (arrowsPos[i][0]))) + 90))

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # draw game elements
    # draw the arrows
    for i in range(6):
        screen.blit(rotatedArrowsSurfaces[i], (arrowsPos[i][0] - 75 / 2, arrowsPos[i][1] - 75 / 2))
    pygame.draw.circle(screen, "red", discoveredCirclePos, circleRadius)
    scoreText = font.render(f"Score: {score}", 1, "black")
    screen.blit(scoreText, (1100, 50))
    livesText = font.render(f"Lives: {lives}", 1, "black")
    screen.blit(livesText, (50, 50))

    # flip() the display
    pygame.display.flip()

    clock.tick(60) # limits FPS to 60

pygame.quit()