import pygame

pygame.init()

WIDTH=1000
HEIGHT=700
fps=60

screen=pygame.display.set_mode((WIDTH,HEIGHT))


galaxy=pygame.image.load("Space invaders/images/space.png")
ship_yell=pygame.image.load("Space invaders/images/spaceship_yellow.png")
ship_red=pygame.image.load("Space invaders/images/spaceship_red.png")

ship_yell_size=pygame.transform.scale(ship_yell,(60,60))
ship_yell_turn=pygame.transform.rotate(ship_yell_size,90)

ship_red_size=pygame.transform.scale(ship_red,(60,60))
ship_red_turn=pygame.transform.rotate(ship_red_size,270)

yell_rec=pygame.Rect(100,250,60,60)
red_rec=pygame.Rect(800,250,60,60)
border=pygame.Rect(497.5,0,5,700)

def yellow_move():
    if keys_pressed[pygame.K_w] and yell_rec.y>0:
        yell_rec.y-=4

    if keys_pressed[pygame.K_a] and yell_rec.x>0:
        yell_rec.x-=4

    if keys_pressed[pygame.K_s] and yell_rec.y<670:
        yell_rec.y+=4

    if keys_pressed[pygame.K_d] and yell_rec.x>0:
        yell_rec.x+=4




clock=pygame.time.Clock()

while True:
    clock.tick(fps)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    keys_pressed=pygame.key.get_pressed()
    yellow_move()
    screen.blit(galaxy,(0,0))
    pygame.draw.rect(screen,"orange",border)
    screen.blit(ship_yell_turn,yell_rec)
    screen.blit(ship_red_turn,red_rec)
    pygame.display.update()
