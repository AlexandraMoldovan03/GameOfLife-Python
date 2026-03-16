import pygame
import random
import time

LUNGIME = 800
INALTIME = 600
MARGINE = 20 


COLOANE = LUNGIME // MARGINE
RANDURI = INALTIME // MARGINE

ALB = (255, 255, 255)
NEGRU = (0, 0, 0)
VERDE = (0, 255, 0)

pygame.init()
ecran = pygame.display.set_mode((LUNGIME, INALTIME))
pygame.display.set_caption("Game of Life")
ceas = pygame.time.Clock()


def creeaza_grila_goala():
    grila = []
    for i in range(RANDURI):
        rand = []
        for j in range(COLOANE):
            rand.append(0) # 0 = moarta, 1 = vie
        grila.append(rand)
    return grila

def populeaza_aleatoriu(grila):
    for i in range(RANDURI):
        for j in range(COLOANE):
            if random.random() < 0.3:
                grila[i][j] = 1
            else:
                grila[i][j] = 0
    return grila


def deseneaza_grila(ecran, grila):
    ecran.fill(NEGRU) 

    for i in range(RANDURI):
        for j in range(COLOANE):
            culoare = NEGRU
            
            if grila[i][j] == 1:
                culoare = VERDE 

            
            pygame.draw.rect(
                ecran,
                culoare,
                (j * MARGINE, i * MARGINE, MARGINE, MARGINE)
            )
            
            pygame.draw.rect(
                ecran,
                ALB,
                (j * MARGINE, i * MARGINE, MARGINE, MARGINE),
                1 
            )
    pygame.display.flip()


def urmatoarea_generatie(grila_curenta):
    grila_noua = creeaza_grila_goala()
    
    for i in range(RANDURI):
        for j in range(COLOANE):
            
            vecini_vii = 0
            
            for x in range(-1, 2):
                for y in range(-1, 2):
                    if x == 0 and y == 0:
                        continue
                    vecin_i = i + x
                    vecin_j = j + y
                    
                    if vecin_i >= 0 and vecin_i < RANDURI and vecin_j >= 0 and vecin_j < COLOANE:
                        vecini_vii += grila_curenta[vecin_i][vecin_j]

            
            stare_curenta = grila_curenta[i][j]

            if stare_curenta == 1:
    
                if vecini_vii < 2 or vecini_vii > 3:
                    grila_noua[i][j] = 0 
                else:
                    grila_noua[i][j] = 1 
            
            else: 
                if vecini_vii == 3:
                    grila_noua[i][j] = 1 
                else:
                    grila_noua[i][j] = 0
                    
    return grila_noua


grila = creeaza_grila_goala()
grila = populeaza_aleatoriu(grila)


rulare = True

while rulare:
    for eveniment in pygame.event.get():
        if eveniment.type == pygame.QUIT:
            rulare = False

    
    deseneaza_grila(ecran, grila)
    
    grila = urmatoarea_generatie(grila)
    
    ceas.tick(10) 
    

pygame.quit()