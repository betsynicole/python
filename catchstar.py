import pygame
import random

pygame.init()

screen=pygame.display.set_mode((800,700))
pygame.display.set_caption("Catch star")

clock=pygame.time.Clock()

WHITE=(255,255,255)
BLUE=(30,100,200)
YELLOW=(255,220,0)
GREEN=(0,200,80)
BLACK=(0,0,0)

score=0
lives=3
speed=3

basket=pygame.Rect(250,440,100,25)


star=pygame.Rect(random.randint(0,580),0,20,20)

font=pygame.font.SysFont(None,35)


running=True
game_over=False

while running:
    clock.tick(60)

    for event in pygame.event.get():

        if event.type==pygame.QUIT:
            running=False
    if not game_over:

        keys=pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            basket.x-=6
        if keys[pygame.K_RIGHT]:
            basket.x+=6
        if basket.left<0:
            basket.left=0
        if basket.right>800:
            basket.right=800

        star.y+=speed

    if basket.colliderect(star):
            score=score+1

            star.x=random.randint(0,600)

            star.y=0
            speed=speed+0.1

    if star.top>500:
        lives-=1

        star.x=random.randint(0,500)

        star.y=0

    if lives<=0:
        game_over=True
        



        




    screen.fill(BLUE)
    pygame.draw.rect(screen,GREEN,basket)

    pygame.draw.circle(screen,YELLOW,star.center,12)


    score_text=font.render("score: "+ str(score),True,WHITE)
    lives_text=font.render("lives: "+str(lives),True,WHITE)

    screen.blit(score_text,(20,20))
    screen .blit(lives_text,(450,20))

    if game_over:
        message=font.render("Game over!",True,WHITE)

        screen.blit(message,(220,230))






    pygame.display.update()
pygame.QUIT()
