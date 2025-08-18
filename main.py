import pygame
import constants
#from constants import *

def main():
    pygame.init()
    pygame.display.set_caption("Asteroids")

    fpsClock = pygame.time.Clock()
    dt = 0

    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        screen.fill("black")

        pygame.display.flip()
        dt = fpsClock.tick(60) / 1000


if __name__ == "__main__":
    main()
