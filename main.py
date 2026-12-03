import sys
import pygame
from core.application import Application

pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
pygame.mixer.set_num_channels(16)  
my_app = Application()
my_app.start()
my_app.run()
sys.exit()
