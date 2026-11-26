#создай игру "Лабиринт"!
from pygame import *
win = display.set_mode((700,500))
beackround = transform.scale((image.load('background.jpg')),(700,500))
win.blit(beackround,(0,0))
f = True

clock = time.Clock()

class Spritek (sprite.Sprite):
    def __init__(self,pl_image,pl_x,pl_y,pl_speed):
        super().__init__()
        self.pl_image = transform.scale(image.load(pl_image),(60,60))
        self.rect = self.pl_image.get_rect()
        self.rect.x = pl_x
        self.rect.y = pl_y
        self.pl_speed = pl_speed
    def blitpl(self):
        win.blit(self.pl_image,(self.rect.x , self.rect.y))

class  Player( Spritek):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.y > 0:
            self.rect.y -= self.pl_speed
        if keys_pressed[K_s] and self.rect.y < 440:
            self.rect.y += self.pl_speed
        if keys_pressed[K_a] and self.rect.x > 0:
            self.rect.x -= self.pl_speed
        if keys_pressed[K_d] and self.rect.x < 640:
            self.rect.x += self.pl_speed
        self.blitpl()
        
class Enemy(Spritek):
    def __init__(self,pl_image,pl_x,pl_y,pl_speed,l_w=None,r_w=None,u_w=None,d_w=None):
        super().__init__(pl_image,pl_x,pl_y,pl_speed)
        self.dairectionH = 'left'
        self.dairectionW = 'up'
        self.left_wall = l_w 
        self.right_wall = r_w 
        self.up_wall = u_w 
        self.down_wall = d_w
    def update(self):
        if self.dairectionH == 'left':
            self.rect.x -=self.pl_speed
        if self.dairectionH == 'right':
            self.rect.x +=self.pl_speed
        self.blitpl()
        if self.rect.x <= self.left_wall:
            self.dairectionH = 'right'
        if self.rect.x >= self.right_wall:
            self.dairectionH = 'left'
    def upp_down(self):
        if self.dairectionW == 'up':
            self.rect.y -= self.pl_speed
        if self.dairectionW == 'down':
            self.rect.y += self.pl_speed
        if self.rect.y <= self.up_wall:
            self.dairectionW = 'down'
        if self.rect.y >= self.down_wall:
            self.dairectionW = 'up'
        self.blitpl()



class Wall(sprite.Sprite):
    def __init__(self,color_1,width,hieght,w_x,w_y,l_w=None,r_w=None,u_w=None,d_w=None):
        self.color_1 = color_1
        self.width = width
        self.hieght = hieght
        self.image = Surface((self.width,self.hieght))
        self.image.fill(color_1)
        self.rect = self.image.get_rect()
        self.rect.x = w_x
        self.rect.y = w_y
        self.dairectionH = 'left'
        self.dairectionW = 'up'
        self.left_wall = l_w 
        self.right_wall = r_w 
        self.up_wall = u_w 
        self.down_wall = d_w
        self.speed = 5
    def blit_wall(self):
        win.blit(self.image,(self.rect.x , self.rect.y))
    def wall_pereezd_up_down(self):
        if self.dairectionW == 'up':
            self.rect.y -= self.speed
        if self.dairectionW == 'down':
            self.rect.y += self.speed
        if self.rect.y <= self.up_wall:
            self.dairectionW = 'down'
        if self.rect.y >= self.down_wall:
            self.dairectionW = 'up'
        self.blit_wall()

    def wall_pereezd_left_right(self):
        if self.dairectionH == 'left':
            self.rect.x -= self.speed
        if self.dairectionH == 'right':
            self.rect.x += self.speed
        if self.rect.x <= self.left_wall:
            self.dairectionH = 'right'
        if self.rect.x >= self.right_wall:
            self.dairectionH = 'left'
        self.blit_wall()



player = Player('hero.png',50,50,10)
cuborgg = Enemy('cyborg.png',260,290,3,l_w = 150,r_w = 660)
cuborgg2 = Enemy('cyborg.png',600,10,2,u_w=10,d_w=380)
prez = Spritek('treasure.png',250,80,0)
wall1 = Wall((134, 189, 240),15,285,150,150,u_w = 0,d_w = 270)
wall2 = Wall((134, 240, 220),240,15,150,150)
wall3 = Wall((136, 134, 240),15,165,200,0)
wall4 = Wall((63, 61, 224),15,200,390,70)
wall5 = Wall((181, 127, 186),390,15,320,420,l_w = 0,r_w=340)
wall6 = Wall((189, 108, 196),150,15,390,260)
wall7 = Wall((136, 134, 240),15,100,530,175)
wall8 = Wall((136, 134, 240),15,100,530,0)

vce = [wall1,wall2,wall3,wall4,wall5,wall6,wall7,wall8,cuborgg,cuborgg2]

player.blitpl()
cuborgg.blitpl()
cuborgg2.blitpl()



mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()
a = True
font.init()
def vragi():
    for i in vce:
        if sprite.collide_rect(player,i):
            font1 = font.Font(None,120)
            question = font1.render(
                'you lose',True,(181, 34, 14))
            win.blit(question,(160,220))
            return False
    return True
def priz():
    if sprite.collide_rect(player,prez):
        font1 = font.Font(None,120)
        question1 = font1.render(
            'you win',True,(21, 209, 62))
        win.blit(question1,(160,220))
        return False
    return True
while f :
    for i in event.get():
        if i.type == QUIT:
            f = False
    if a :
        win.blit(beackround,(0,0))
        wall1.blit_wall()
        wall2.blit_wall()
        wall3.blit_wall()
        wall4.blit_wall()
        wall5.blit_wall()
        wall6.blit_wall()
        wall7.blit_wall()
        wall8.blit_wall()
        prez.blitpl()
        wall1.wall_pereezd_up_down()
        wall5.wall_pereezd_left_right()
        player.update()
        cuborgg.update()
        cuborgg2.upp_down()
        a = vragi() and priz()
    clock.tick(60)
    display.update()