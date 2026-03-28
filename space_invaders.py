import pygame
import random
import math

# --- 1. INITIALIZATION ---
pygame.init()
screen_width = 640
screen_height = 480
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()

# --- 2. ASSETS & FONT ---
# Load images once
background_img = pygame.image.load("background.jpg")
background_img = pygame.transform.scale(background_img, (640, 480))

player_img = pygame.image.load("space.png")
player_img = pygame.transform.scale(player_img, (64, 64))

enemy_raw = pygame.image.load("ufo.png")
enemy_img = pygame.transform.scale(enemy_raw, (44, 44))

bullet_raw = pygame.image.load("bullet.png")
bullet_img = pygame.transform.scale(bullet_raw, (16, 32))

# Score Setup
score_value = 0
font = pygame.font.Font('freesansbold.ttf', 24)
over_font = pygame.font.Font('freesansbold.ttf', 64)

def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 0, 0))
    screen.blit(over_text, (130, 200))

# --- 3. CLASSES ---

class Enemy:
    def __init__(self):
        self.x = random.randint(0, 596)
        self.y = random.randint(30, 150)
        self.speed = 1.8 
        self.change_x = self.speed

    def move(self):
        self.x += self.change_x
        if self.x <= 0:
            self.change_x = self.speed
            self.y += 30
        elif self.x >= 596:
            self.change_x = -self.speed
            self.y += 30

    def draw(self):
        screen.blit(enemy_img, (self.x, self.y))

class Bullet:
    def __init__(self):
        self.x = 0
        self.y = 400
        self.speed = 12
        self.state = "ready"

    def fire(self, x, y):
        self.state = "fire"
        self.x = x + 24
        self.y = y

    def move(self):
        if self.state == "fire":
            self.y -= self.speed
        if self.y <= 0:
            self.state = "ready"
            self.y = 400

    def draw(self):
        if self.state == "fire":
            screen.blit(bullet_img, (self.x, self.y))

# --- 4. OBJECT SETUP ---
playerX = 288
playerY = 400
playerX_change = 0
player_speed = 6

enemies = [Enemy() for i in range(5)]
bullet = Bullet()
game_is_over = False

# --- 5. MAIN LOOP ---
run = True
while run:
    screen.blit(background_img, (0, 0))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -player_speed
            if event.key == pygame.K_RIGHT:
                playerX_change = player_speed
            if event.key == pygame.K_SPACE:
                if bullet.state == "ready":
                    bullet.fire(playerX, playerY)
                
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_change = 0

    if not game_is_over:
        # Player Movement
        playerX += playerX_change
        if playerX <= 0: playerX = 0
        elif playerX >= 576: playerX = 576

        # Enemy Logic
        for e in enemies:
            e.move()
            e.draw()

            # Collision Check
            distance = math.sqrt(math.pow(e.x - bullet.x, 2) + math.pow(e.y - bullet.y, 2))
            if distance < 30:
                bullet.state = "ready"
                bullet.y = 400
                score_value += 1
                e.x = random.randint(0, 596)
                e.y = random.randint(30, 150)
                e.speed+=0.3
            
            # Game Over Trigger
            if e.y > 380:
                game_is_over = True

        bullet.move()
        bullet.draw()
        screen.blit(player_img, (playerX, playerY))
        show_score(10, 10)
    else:
        game_over_text()
        show_score(250, 270) # Show final score below Game Over

    pygame.display.update()
    clock.tick(60)

pygame.quit()