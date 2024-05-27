# Example file showing a basic pygame "game loop"
import pygame, random, math

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

target = [random.randint(10, 1270), random.randint(10, 710)]

arrowPos = [640, 360]
arrowPoints = [(arrowPos[0] - 75 / 2, arrowPos[1] - 75 / 2), (arrowPos[0] + 75 / 2, arrowPos[1]), (arrowPos[0] - 75 / 2, arrowPos[1] + 75 / 2), (arrowPos[0] - 25 / 2, arrowPos[1])]

angle = math.degrees(math.atan2(target[1] - arrowPos[1], target[0] - arrowPos[0]))

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            target = [random.randint(10, 1270), random.randint(10, 710)]
            angle = math.degrees(math.atan2(target[1] - arrowPos[1], target[0] - arrowPos[0]))
            print(angle)

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # RENDER YOUR GAME HERE
    pygame.draw.polygon(screen, "black", [(arrowPos[0] + math.cos(math.radians(angle + 135)) * 75 / 2 * math.sqrt(2), arrowPos[1] + math.sin(math.radians(angle + 135)) * 75 / 2 * math.sqrt(2)), (arrowPos[0] + math.cos(math.radians(angle)) * 75 / 2, arrowPos[1] + math.sin(math.radians(angle)) * 75 / 2), (arrowPos[0] + math.cos(math.radians(angle + 225)) * 75 / 2 * math.sqrt(2), arrowPos[1] + math.sin(math.radians(angle + 225)) * 75 / 2 * math.sqrt(2)), (arrowPos[0] + math.cos(math.radians(angle + 180)) * 25 / 2, arrowPos[1] + math.sin(math.radians(angle + 180)) * 25 / 2)])
    pygame.draw.circle(screen, "red", target, 10)
    pygame.draw.arc(screen, "blue", (280, 0, 720, 720), 0, -math.atan2(target[1] - arrowPos[1], target[0] - arrowPos[0]))
    pygame.draw.circle(screen, "blue", arrowPos, 3)
    pygame.draw.line(screen, "blue", arrowPos, target)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()