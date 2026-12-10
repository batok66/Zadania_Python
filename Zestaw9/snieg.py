import pygame
import random
import sys

from flake import Flake

# ustawienia okna
pygame.init()
WIDTH = 500
HEIGHT = 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PADAJACY SNIEG!")
clock = pygame.time.Clock()

# parametry gry
FLAKE_COLOR = (255,255,255)
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 72)

flakes = []
spawn_timer = 0
delay = 500

score = 0

game_status = "menu"

running = True
while running:
    interval = clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if game_status in ("menu", "end"):
                flakes = []
                spawn_timer = 0
                score = 0
                game_status = "game"


        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and game_status == "game":
            for flake in flakes:
                if flake.hit(event.pos):
                    flakes.remove(flake)
                    score += 1
                    break

    if game_status == "game":

        # opoznienie miedzy spawnem platkow
        spawn_timer += interval
        if spawn_timer >= delay:
            spawn_timer = 0
            size = random.randrange(15, 40)
            x = random.randint(0, WIDTH - size)
            flakes.append(Flake(x, -size, size, 2, FLAKE_COLOR))

        # spadanie platkow
        for flake in flakes:
            flake.update()
            if flake.reached_bottom(HEIGHT):
                game_status = "end"

        # rysowanie platkow
        screen.fill((0, 0, 0))
        for flake in flakes:
            flake.draw(screen)

        # wynik
        score_text = font.render(f"Wynik: {score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))

    elif game_status == "menu":
        title = big_font.render("PADAJĄCY ŚNIEG!", True, (200, 225, 255))
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40)))

        hint = font.render("Naciśnij SPACJĘ, żeby zacząć grać", True, (255, 255, 255))
        screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20)))

    elif game_status == "end":
        over = big_font.render("KONIEC GRY", True, (255, 80, 80))
        screen.blit(over, over.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40)))

        result = font.render(f"Wynik: {score}", True, (255, 255, 255))
        screen.blit(result, result.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20)))

        again = font.render("SPACJA = zagraj ponownie", True, (0, 180, 0))
        screen.blit(again, again.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 60)))

    pygame.display.flip()

pygame.quit()
sys.exit()