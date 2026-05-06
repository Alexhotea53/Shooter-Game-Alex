from pygame import *


class GameSprite(sprite.Sprite):
    def __init__(self,player_image,player_x, player_y,player_speed):
        super().__init__()
        self.player_image = transform.scale(image.load(player_image),(65,65))
        self.rect=self.player_image.get_rect()
        self.rect_x=player_x
        self.rect_y = player_y
        self.speed = player_speed
    def display_sprite(self):
        window.blit(self.player_image,(self.rect_x,self.rect_y))


class Player(GameSprite):
    def ubdate(self):
        keys=key.get_pressed()
        if keys[K_a] and self.rect.x >65:
            self.rect.x= self.rect.x -self.speed
        if keys[K_d] and self.rect.x > 635:
            self.rect.x = self.rect.x + self.speed
        if keys[K_s] and self.rect.y >435:
            self.rect.x= self.rect.y +self.speed
        if keys[K_w] and self.rect.y >65:
            self.rect.x= self.rect.y -self.speed
class Enemy(GameSprite):
    def update(self):
        if self.rect.x >= 470:
            self.slide = "right"
        if self.slide.x >= win_width -85:
            self.side = "left"
        if self.side =="left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed


person1=GameSprite('dog.jpg',320,280,6.7)

class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.color_1 = color_1
        self.color_2 = color_2
        self.color_3 = color_3
        self.width = wall_width
        self.height = wall_height
        self.image = Surface((self.width, self.height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x= wall_x
        self.rect.y= wall_y

    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

win_width = 700
win_height = 500
window = display.set_mode((win_width,win_height))
display.set_caption("maze")
background = transform.scale(image.load("a.jpg"),(700,500))

player = Player('Hero.jpg', 5,win_height -80, 4)
monster = Enemy('Monster.png', -80, 280, 2)
final=GameSprite('Tresure.jpg', win_width -120,win_height -80,0)

w1= Wall(154, 205, 50, 100, 20, 450, 10)
w2= Wall(154, 205, 50, 100, 480, 350, 10)
w3= Wall(154, 205, 50, 100, 20, 10, 380)
game=True
clock=time.Clock()
while game:
    window.blit(background,(0,0))
    person1.display_sprite()
    for e in event.get():
        if e.type==QUIT:
            game=False

    w1.draw_wall()
    w2.draw_wall()
    w3.draw_wall()
    display.update()
    clock.tick(60)
