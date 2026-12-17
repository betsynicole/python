import pygame
import random

pygame.init()

screen=pygame.display.set_mode((1000,800))
pygame.display.set_caption("Snake game")

BLACK=(0,0,0)
GREEN=(0,200,0)
RED=(255,0,0)
WHITE=(255,255,255)

font=pygame.font.SysFont(None,35)

snake=[(300,300)]

direction=(20,0)

food=(random.randrange(0,600,20),random.randrange(0,600,20))

running=True
game_over=False
score=0

clock=pygame.time.Clock()

while running:
    clock.tick(10)

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        

        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP and direction !=(0,20):
                direction=(0,-20)

            if event.key==pygame.K_DOWN and direction !=(0,-20):
                direction=(0,20)

            if event.key==pygame.K_LEFT and direction !=(20,0):
                direction=(-20,0)


            if event.key==pygame.K_RIGHT and direction !=(-20,0):
                direction=(20,0)








    if not game_over:
        head_x=snake[0][0]+direction[0]
        head_y=snake[0][1]+direction[1]

        new_head=(head_x,head_y)

        snake.insert(0,new_head)

        if new_head==food:
            score=score+1
            food=(random.randrange(0,600,20),random.randrange(0,600,20))
        
        else:
            snake.pop()

        if (head_x<0 or head_x>=800 or head_y<0 or head_y>=1000):
            game_over=True












    screen.fill(BLACK)

    for part in snake:
        pygame.draw.rect(screen,GREEN,(part[0],part[1],20,20))

    pygame.draw.rect(screen,RED,(food[0],food[1],20,20))

    score_text=font.render("Score: "+str(score),True,WHITE)

    screen.blit(score_text,(10,10))

    if game_over:
        message=font.render("GAME OVER!",True,RED)

        screen.blit(message,(290,280))







    pygame.display.update()
pygame.QUIT()
