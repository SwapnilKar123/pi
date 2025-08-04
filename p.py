import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
pygame.display.set_caption("cute cheetah in forest")
bg=pygame.transform.scale(pygame.image.load("bg.png").convert(),(500,500))
cheetah=pygame.transform.scale(pygame.image.load("pic.png").convert_alpha(),(300,300))
crect=cheetah.get_rect(center=(200,180))
text=pygame.font.Font(None,36).render("hello world",True,pygame.Color("black"))
trect=text.get_rect(center=(200,380))
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    screen.blit(bg,(0,0))
    screen.blit(cheetah,crect)
    screen.blit(text,trect)
    pygame.display.flip()