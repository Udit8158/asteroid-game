import os
import sys
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    # Initializing pygame
    pygame.init()
    clock = pygame.time.Clock()

    # Creating a screen instance
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Create groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Add the player and asteroid classes in the groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)


    # Create a player 
    player = Player(x=SCREEN_WIDTH/2, y=SCREEN_HEIGHT/2)

    # New astroids
    new_asteroids = AsteroidField()

    # Gameloop
    while True:
        log_state()

        # setting 60 FPS
        dt = clock.tick(60) / 1000 # ms to seconds

        screen.fill("black")

        # update
        updatable.update(dt)

        # check for collision
        for thing in asteroids:
            # astroide collision with player
            if thing.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            
            # astroid collision with shots
            for bullet in shots:
                if thing.collides_with(bullet):
                    log_event("asteroid_shot")
                    bullet.kill() # remove the shot
                    thing.split() # split the asteroid
                

        
        # draw
        for thing in drawable:
            thing.draw(screen)
        
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
