import pygame as pg
from random import randint, choice
from customtkinter import*


SCREEN_WIDTH = 400
SCREEN_HEIGHT = 400

pg.init()
window = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pg.time.Clock()
PlayerImage = pg.image.load("images.jpg").convert_alpha()
COLORS = [(255, 251, 0), (79, 158, 5), (114, 138, 255)]


class Player:
    def __init__(self):
        self.color = choice((0,0,0))
        self.size = 50
        self.x = randint(self.size, SCREEN_WIDTH - self.size)
        self.y = randint(self.size, SCREEN_HEIGHT - self.size)
        self.centerx = 0
        self.centery = 0
        self.player_image = PlayerImage.get_rect(center=(self.centerx, self.centery))

    def draw(self):
       window.blit(PlayerImage, self.player_image)
       ball = pg.draw.circle(window, self.color, (self.x, self.y), self.size)
       self.centerx = ball.centerx 
       self.centery = ball.centery
    
    def update(self, side):
        if side[pg.K_a]:
            if self.centerx - self.size > 0:
                self.x -= 5
        elif side[pg.K_d]:
            self.x += 5
        elif side[pg.K_w]:
            self.y -= 5
        elif side[pg.K_s]:
            self.y += 5

    def eat(self, foods):
        player_pos = pg.math.Vector2((self.centerx, self.centery))
        for i in range(len(foods)):
            food_pos = pg.math.Vector2((foods[i].centerx, foods[1].centery))
            distance = player_pos.distance_to(food_pos) - self.size
            if distance <= 0:
                foods[i] = Ball_enemy()
                self.size += 1


class Ball_enemy:
    def __init__(self):
        self.color = choice(COLORS)
        self.size = randint(10, 30)
        self.centerx = 0
        self.centery = 0
        self.x = randint(self.size, SCREEN_WIDTH - self.size)
        self.y = randint(self.size, SCREEN_HEIGHT - self.size)

    def draw(self):
        ball = pg.draw.circle(window, self.color, (self.x, self.y), self.size)
        self.centerx = ball.centerx 
        self.centery = ball.centery

running = True

foods = []
for f in range(10):
    foods.append(Ball_enemy())

player = Player()

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False


    window.fill('red')
    player.draw()
    player.eat(foods)
    for food in foods:
        food.draw()

    key = pg.key.get_pressed()
    player.update(key)


    pg.display.flip()
    clock.tick(60)

pg.quit()

if __name__ =="__main__":
    running = True
    foods = [Ball_enemy() for _ in range(20)]
    player = Player()

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

window.fill('red')
player.draw()
player.eat(foods)
for food in foods:
    food.draw()

player.update(pg.key.get_pressed())
pg.display.flip()
clock.tick(60)
pg.quit()