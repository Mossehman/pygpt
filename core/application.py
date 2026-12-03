import sys
import pygame
import core.utility.gamerunning as gamerunning
from core.scenemanager import SceneManager
from core.time import Time
from core.gamerenderer import GameRenderer
from core.physicsmanager import PhysicsManager
from core.utility.inputmanager import InputManager
from core.utility.mousemanager import MouseManager
from core.test.test_scene import TestScene


class Application:

    def start(self):
        my_scene = TestScene("Start scene")
        SceneManager.load_scene(my_scene)
        pass
    
    def run(self):
        GameRenderer.init_screen()
        while gamerunning.is_game_running:
            Time.run() # Update the stopwatch accordingly
            # print(1/Time.get_deltatime_unscaled())
            PhysicsManager.update_ticks()
            GameRenderer.update_layout()
            InputManager.initialise()
            MouseManager.initalise()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    gamerunning.is_game_running = False
                    break
                GameRenderer.translate_event(event)
                MouseManager.poll_events(event)
                InputManager.poll_events(event)
            SceneManager.run_scenes()
            pygame.display.flip()

        pygame.quit()