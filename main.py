import random

import pygame

WIDTH = 600
HEIGHT = 600
FPS = 400


clock = pygame.time.Clock()

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))

running = True

background = pygame.image.load('images (7).jpg')
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

STARTING_PLAYER_X = 200
STARTING_PLAYER_Y = 200

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('IMG_1333.PNG')
        self.width = 100
        self.height = 100
        self.speedx = 0
        self.speedy = 0
        self.image = pygame.transform.scale(self.image, (self.width, self.height))
        self.rect = self.image.get_rect(center=(x, y))
        self.coins = 0
        self.lives = 3
    def move(self):
        self.rect.x += self.speedx
        self.rect.y += self.speedy
    def reset(self):
        global running
        self.lives -= 1
        if self.lives <= 0:
            running = False
        self.rect.x = STARTING_PLAYER_X
        self.rect.y = STARTING_PLAYER_Y


class Spike(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('57fe53e8a2c7f157b977c4db.png')
        self.width = 100
        self.height = 100
        self.speedx = 0
        self.speedy = 0
        self.image = pygame.transform.scale(self.image, (self.width, self.height))
        self.rect = self.image.get_rect(center=(x, y))

class Coin(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('10376_0.png')
        self.image = pygame.transform.scale(self.image, (80, 80))
        self.rect = self.image.get_rect(center=(x, y))

class Potion(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('Coca-Cola.png')
        self.image = pygame.transform.scale(self.image, (80, 80))
        self.rect = self.image.get_rect(center=(x, y))

def show_text(label, x, y):
    f1 = pygame.font.Font(None, 36)
    text = f1.render(label, True, (180, 0, 0))
    screen.blit(text, (x, y))


player = Player(10, 10)
spikes = [Spike(500, 500), Spike(200, 550)]
coins = [Coin(random.randint(0,500), random.randint(0,500)),Coin(random.randint(0,500), random.randint(0,500))]
win = pygame.image.load('6b7aa932a21fa3fb8f2e487bc4b99afd9f03cbe6d996951a794d1e84938974a48362179b59f0b01770f7336b66f2b274.jpg')
win = pygame.transform.scale(win, (WIDTH, HEIGHT))
potions = [Potion(random.randint(0,500), random.randint(0,500))]

time_elapsed = 0
is_win = False
potion_time_elapsed = 0
potion_worked = False
MOVE_SPEED = 1


while running:
    if is_win:
        screen.blit(win, (0, 0))
        pygame.display.flip()
    else:
        screen.blit(background, (0, 0))
        dt = clock.tick()
        time_elapsed += dt

        for coin in coins:
            screen.blit(coin.image, (coin.rect.x, coin.rect.y))
            if player.rect.colliderect(coin.rect):
                player.coins += 1
                if player.coins > 2:
                    is_win = True
                coins.remove(coin)
                coins.append(Coin(random.randint(0,500), random.randint(0,500)))
        for spike in spikes:
            screen.blit(spike.image, (spike.rect.x, spike.rect.y))
            if player.rect.colliderect(spike.rect):
                player.reset()
        for potion in potions:
            screen.blit(potion.image, (potion.rect.x, potion.rect.y))
            if player.rect.colliderect(potion.rect):
                MOVE_SPEED = 3
                potion_worked = True
                potions.remove(potion)
        if potion_worked:
            potion_time_elapsed += dt
            if potion_time_elapsed > 500:
                MOVE_SPEED = 1
                potion_time_elapsed = 0
                potion_worked = False
        screen.blit(player.image, (player.rect.x, player.rect.y))
        player.move()
        show_text("Жизни: %s" % player.lives, 10, 50)
        f1 = pygame.font.Font(None, 36)
        cointext = f1.render("Монеты: %s" % player.coins, True, (255, 192, 203))
        screen.blit(cointext, (10, 20))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_d and player.rect.x < WIDTH - player.height:
                    player.speedx = 1*MOVE_SPEED
                if event.key == pygame.K_a and player.rect.x > 0:
                    player.speedx = -1*MOVE_SPEED
                if event.key == pygame.K_s and player.rect.y < WIDTH - player.height:
                    player.speedy = 1*MOVE_SPEED
                if event.key == pygame.K_w and player.rect.y > 0:
                    player.speedy = -1*MOVE_SPEED
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_d or event.key == pygame.K_a:
                    player.speedx = 0
                if event.key == pygame.K_s or event.key == pygame.K_w:
                    player.speedy = 0

    clock.tick(FPS)




    pygame.display.flip()