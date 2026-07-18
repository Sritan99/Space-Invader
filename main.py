import pygame

pygame.init()

WIDTH=1000
HEIGHT=700
fps=60

red_health=5
yellow_health=5

red_bullets=[]
yellow_bullets=[]

screen=pygame.display.set_mode((WIDTH,HEIGHT))


galaxy=pygame.image.load("Space invaders/images/space.png")
ship_yell=pygame.image.load("Space invaders/images/spaceship_yellow.png")
ship_red=pygame.image.load("Space invaders/images/spaceship_red.png")

grenade=pygame.mixer.Sound("Space invaders/Grenade+1.mp3")
shot=pygame.mixer.Sound("Space invaders/Gun+Silencer.mp3")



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

    if keys_pressed[pygame.K_d] and yell_rec.x<435:
        yell_rec.x+=4


def red_move():
    if keys_pressed[pygame.K_UP] and red_rec.y>0:
        red_rec.y-=4

    if keys_pressed[pygame.K_LEFT] and red_rec.x>505:
        red_rec.x-=4

    if keys_pressed[pygame.K_DOWN] and red_rec.y<670:
        red_rec.y+=4

    if keys_pressed[pygame.K_RIGHT] and red_rec.x<940:
        red_rec.x+=4


font1=pygame.font.SysFont("Times New Roman",45)
font2=pygame.font.SysFont("Times New Roman",70)


clock=pygame.time.Clock()

while True:
    clock.tick(fps)
    for event in pygame.event.get():
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE:
                bullet=pygame.Rect(yell_rec.x+65,yell_rec.y+28,10,5)
                shot.play()
                yellow_bullets.append(bullet)
            if event.key==pygame.K_SLASH:
                bullet=pygame.Rect(red_rec.x-11,red_rec.y+28,10,5)
                shot.play()
                red_bullets.append(bullet)
        if event.type==pygame.QUIT:
            pygame.quit()
    

    keys_pressed=pygame.key.get_pressed()
    red_move()
    yellow_move()
    screen.blit(galaxy,(0,0))
    pygame.draw.rect(screen,"orange",border)
    screen.blit(ship_yell_turn,yell_rec)
    screen.blit(ship_red_turn,red_rec)
    for i in red_bullets:
        pygame.draw.rect(screen,"red",i)
        i.x-=8
        if i.colliderect(yell_rec):
            grenade.play()
            red_bullets.remove(i)
            yellow_health-=1
    for i in yellow_bullets:
        pygame.draw.rect(screen,"yellow",i)
        i.x+=8
        if i.colliderect(red_rec):
            grenade.play()
            yellow_bullets.remove(i)
            red_health-=1
        
            
    if red_health>0 and yellow_health==0:
        text3=font2.render("Red has won",False,"White")
        screen.blit(text3,(340,310))
        pygame.display.update()
        pygame.time.wait(3500)
        break
    if red_health==0 and yellow_health>0:
        text3=font2.render("Yellow has won",False,"White")
        screen.blit(text3,(340,310))
        pygame.display.update()
        pygame.time.wait(3500)
        break


             
   
    text1=font1.render(str(yellow_health),True,"White")

    text2=font1.render(str(red_health),True,"White")
    
    screen.blit(text2,(950,30))
    screen.blit(text1,(50,30))
    pygame.display.update()


