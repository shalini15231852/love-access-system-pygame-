import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Love Access System ❤️")

clock = pygame.time.Clock()

font_big = pygame.font.SysFont("arial", 55, bold=True)
font_main = pygame.font.SysFont("arial", 28)

password = ""
correct_password = "mylove"   # <-- type this in the app
state = "login"

message = """Happy Valentine's Week My Love ❤️

You are my happiness.
My peace.
My favorite notification.

Forever Together: 100%
Love Level: Infinite ♾️

Access to My Heart Granted 💖"""

displayed_text = ""
text_index = 0

class Heart:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = HEIGHT + 20
        self.speed = random.uniform(1, 3)

    def move(self):
        self.y -= self.speed

    def draw(self):
        pygame.draw.circle(screen, (255, 0, 120), (int(self.x), int(self.y)), 8)

hearts = []

running = True
while running:
    screen.fill((25, 0, 40))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if state == "login":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if password == correct_password:
                        state = "reveal"
                    else:
                        password = ""
                elif event.key == pygame.K_BACKSPACE:
                    password = password[:-1]
                else:
                    password += event.unicode

    if state == "login":
        title = font_big.render("Enter Love Password", True, (255, 100, 150))
        screen.blit(title, (200, 180))

        stars = font_big.render("*" * len(password), True, (255, 255, 255))
        screen.blit(stars, (400, 300))

    elif state == "reveal":

        if text_index < len(message):
            displayed_text += message[text_index]
            text_index += 1

        if random.randint(1, 8) == 1:
            hearts.append(Heart())

        for heart in hearts:
            heart.move()
            heart.draw()

        lines = displayed_text.split("\n")
        for i, line in enumerate(lines):
            render = font_main.render(line, True, (255, 255, 255))
            screen.blit(render, (150, 120 + i * 35))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
