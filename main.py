import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player

def main():
    # Initializing pygame
    pygame.init()
    clock = pygame.time.Clock()

    # Creating a screen instance
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Create a player 
    player = Player(x=SCREEN_WIDTH/2, y=SCREEN_HEIGHT/2)

    # Gameloop
    while True:
        log_state()
        dt = clock.tick(60) / 1000 # ms to seconds

        screen.fill("black")
        player.draw(screen)
        player.update(dt)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
