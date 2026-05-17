import pygame
import random
pygame.init()
a=pygame.display.set_mode((1600,800))
b=True
score=0
screen=pygame.font.SysFont("Arial",25)
pic_fish=pygame.image.load("fish.png")
pic_fish_pos=pic_fish.get_rect(center=(500,200))
pic_jelly=pygame.image.load("jellyfish.png")
pic_jelly_pos=pic_jelly.get_rect(center=(600,400))
pic_m1=pygame.image.load("monster.png")
pic_m1_pos=pic_m1.get_rect(center=(1400,700))
pic_p=pygame.image.load("player.png")
pic_p_pos=pic_p.get_rect(center=(400,600))
pic_wall=pygame.image.load("wall.png")
pic_wall_pos=pic_wall.get_rect(center=(0,0))
while b:
      a.fill("blue")
      for i in pygame.event.get():
        if i.type== pygame.QUIT:
            b=False
        elif i.type== pygame.KEYDOWN:
            if i.key==pygame.K_UP:
                pic_p_pos.move_ip(0,-20)
            if i.key==pygame.K_DOWN:
                pic_p_pos.move_ip(0,30)
            if i.key==pygame.K_LEFT:
                pic_p_pos.move_ip(-30,0)
            if i.key==pygame.K_RIGHT:
                pic_p_pos.move_ip(40,0)
      pic_fish_pos.move_ip(2,0)
      pic_jelly_pos.move_ip(0,2)
      pic_wall_pos.move_ip(0,2)
      if pic_fish_pos.x>1600:
          pic_fish_pos.x=random.randint(-2300,0)
          pic_fish_pos.y=random.randint(0,600)
      if pic_jelly_pos.y>800:
          pic_jelly_pos.y=random.randint(-4000,0)
          pic_jelly_pos.x=random.randint(200,1400)
      if pic_wall_pos.y>800:
          pic_wall_pos.y=random.randint(-1500,0)
      if pygame.Rect.colliderect(pic_wall_pos,pic_p_pos):
##            pic_p_pos.x=pic_p_pos.x+30
            pic_p_pos.move_ip(30,0)
      if pygame.Rect.colliderect(pic_fish_pos,pic_p_pos):
            pic_p_pos.x=pic_fish_pos.x
            pic_p_pos.y=pic_fish_pos.y
      if pygame.Rect.colliderect(pic_jelly_pos,pic_p_pos):
            pic_p_pos.y=pic_jelly_pos.y
            pic_p_pos.x=pic_jelly_pos.x
      if pygame.Rect.colliderect(pic_m1_pos,pic_p_pos):
            b=False           
      a.blit(pic_fish,pic_fish_pos)
      a.blit(pic_jelly,pic_jelly_pos)
      a.blit(pic_m1,pic_m1_pos)
      a.blit(pic_p,pic_p_pos)
      a.blit(pic_wall,pic_wall_pos)
      score=score+1
      scr=screen.render(f"SCORE:{score}",True,"Red")
      a.blit(scr,(800,100))
      pygame.display.flip()
print("Your total score is:",score)
pygame.quit()
