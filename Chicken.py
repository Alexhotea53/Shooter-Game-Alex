import random


from pygame import *

window =display.set_mode((700 ,500))
display.set_caption("Chicken")
background = transform.scale(image.load("space.jpg") ,(700 ,500))

counter_misst=0
score=0
class GameSprite(sprite.Sprite):
    def __init__(self ,player_image, player_x ,player_y ,size_x, size_y ,player_speed):
        super().__init__()
        self.speed = player_speed
        self.image = transform.scale(image.load(player_image) ,(size_x, size_y))
        self.rect= self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def display_sprite(self):
        window.blit(self.image ,(self.rect.x ,self.rect.y))


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys [K_a] and self.rect.x >100:
            self.rect.x = self.rect.x - self.speed
        if keys [K_d] and self.rect.x <600:
            self.rect.x = self.rect.x + self.speed
    def shot(self):
        bullet = Bullet("bullet.png", self.rect.centerx,self.rect.y, 20,20, 4)
        bullets.add(bullet)
class Enemny(GameSprite):
    def update(self):
        self.rect.y= self.rect.y+ self.speed
        if self.rect.y>600:
            self.rect.y = 20
            self.rect.x = random.randint(50, 451)
            global counter_misst
            counter_misst = counter_misst + 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y = self.rect.y - self.speed
        if self.rect.y <= 0:
            self.kill()

chicken = Player("Roket.jpg",400, 350, 70,50,20)
aliens = sprite.Group()
for i in range (5):
    alien= Enemny("Martieni.jpg",random.randint(50,451),20,70,50,random.randint(1,4) )
    aliens.add(alien)

run = True
clock = time.Clock()
fps = 60
game_finish=False


font.init()
style = font.Font(None,35)
bullets = sprite.Group()
while run:

    for e in event.get():
        if e.type == QUIT:
            run= False
        else:
            if e.type == KEYDOWN:
                if e.key == K_SPACE:
                    chicken.shot()
    if game_finish ==False  :
        window.blit(background,(0,0))
        aliens.draw(window)
        text_alien = style.render('Missed:'+ str(counter_misst),1,(160,200,0))
        text_score = style.render('Score:' + str(score), 1, (130, 200, 0))
        window.blit(text_alien,(10,20))
        window.blit(text_score, (10, 50))
        bullets.update()
        bullets.draw(window)
        aliens.update()
        chicken.update()
        chicken.display_sprite()
        coliziuni=sprite.groupcollide(bullets,aliens, True ,True)
        for c in coliziuni:
            alien = Enemny("Martieni.jpg", random.randint(50, 451), 20, 70, 50, random.randint(1, 4))
            aliens.add(alien)
            score=score+1
        if score >= 10:
            game_finish = True
    else:
            window.blit(background, (0, 0))
            text_winner = style .render('Blak People Wins',1,(160,200,0))
            window.blit(text_winner,(250, 250))


    clock.tick(fps)
    display.update()
