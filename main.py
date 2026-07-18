import pygame
from sys import exit
pygame.init()

def main():

    win = pygame.display.set_mode((500,500))
    win.fill('white')
    pygame.display.set_caption('practice_1')

    act = False

    Red = (255,0,0)
    Green = (0,255,0)
    Blue = (0,0,255)
    color = ('White')

    block_1 = pygame.Surface((50,50))
    block_1.fill(Red)
    block_1_rect = block_1.get_rect(topleft = (350,0))

    block_2 = pygame.Surface((50,50))
    block_2.fill(Green)
    block_2_rect = block_2.get_rect(topleft = (400,0))

    block_3 = pygame.Surface((50,50))
    block_3.fill(Blue)
    block_3_rect = block_3.get_rect(topleft = (450,0))

    block_4 = pygame.Surface((100,80))
    block_4.fill('Pink')
    block_4_rect = block_4.get_rect(bottomright = (500,500))

    clock = pygame.time.Clock()
    while True:
        left = pygame.mouse.get_pos()[0]
        top = pygame.mouse.get_pos()[1]
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                act = True
                if block_4_rect.collidepoint(event.pos):
                    win.fill('white')
                    color = ('White')
                if block_3_rect.collidepoint(event.pos):
                    color = Blue
                if block_2_rect.collidepoint(event.pos):
                    color = Green
                if block_1_rect.collidepoint(event.pos):
                    color = Red
            elif event.type == pygame.MOUSEBUTTONUP:
                act = False
            if act == True:
                if event.type == pygame.MOUSEMOTION:
                    pygame.draw.ellipse(win, color, pygame.Rect(left, top, 7,7))
                    
        win.blit(block_1, block_1_rect)  
        win.blit(block_2, block_2_rect) 
        win.blit(block_3, block_3_rect) 
        win.blit(block_4, block_4_rect)
        pygame.display.update()
        clock.tick(120)


if __name__ == "__main__":
    main()
