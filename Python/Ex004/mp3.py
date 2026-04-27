import pygame

pygame.mixer.init()
pygame.mixer.music.load(musica.mp3)
#nn tenho musica baixadas
pygame.mixer.music.play()
pygame.event.wait()