from core.component import Component
from core.eventhandler import AppEvent
from core.gamerenderer import GameRenderer
from core.gameobject import GameObject
from core.eventhandler import AppEvent
from utility.inputmanager import InputManager
from core.scenemanager import SceneManager
from core.scene import Scene
from core.time import Time

from components.spriterenderer import SpriteRenderer
from components.button import Button

from utility.vec2 import Vec2
import utility.easing as Easing

from aaron.lerpcomponent import Lerp
from aaron.hovereffect import HoverEffect

import pygame

class PauseManager(Component):
    def __init__(self, current_scene, enabled=True):
        super().__init__(enabled)
        self.paused = False
        self.can_pause = True
        self.unpause_button = None
        self.poll_inputs = True
        self.current_scene = current_scene


    def update(self, params=None):
        if (self.can_pause == False):
            if (self.paused == True and self.unpause_button is not None):
                self.unpause()
            return

        if (self.poll_inputs == False):
            return

        if (self.paused and InputManager.key_pressed(pygame.K_ESCAPE)):
            self.unpause()
        elif (self.paused == False and InputManager.key_pressed(pygame.K_ESCAPE)):
            self.pause(self.current_scene)


    def pause(self, current_scene):
        self.paused = True
        screen_center = Vec2(GameRenderer.width * 0.5, GameRenderer.height * 0.5)
        self.poll_inputs = False
        Time.time_scale = 0.0
        background = GameObject("Background")
        background_spr = background.add_component(SpriteRenderer("black_pixel.png"))
        background_spr.opacity = 0
        background_spr.apply_camera_scaling = False
        background_spr.layer = 10000
        background.transform.position = screen_center
        background.transform.scale = Vec2(GameRenderer.width, GameRenderer.height)

        def background_opacity(f):
            background_spr.opacity = f

        background_lerp = background.add_component(Lerp(0, 0.7, 0.4)).on_lerp(background_opacity).set_playing(True).set_unscaled(True)


        pause_text = GameObject("Pause text")
        pause_spr = pause_text.add_component(SpriteRenderer("paused.png"))
        pause_spr.opacity = 0
        pause_spr.apply_camera_scaling = False
        pause_spr.layer = 10001
        pause_text.transform.position = screen_center
        target_scale = Vec2(288, 82) * 1.2
        start_scale = target_scale * 4

        def pause_scale(v):
            pause_text.transform.scale = v
            print(v)

        def pause_opacity(f):
            pause_spr.opacity = f

        pause_text.add_component(Lerp(start_scale, target_scale, 0.6, 0.5, Easing.ease_in_circ)).on_lerp(pause_scale).set_playing(True).set_unscaled(True)
        pause_text.add_component(Lerp(0, 1, 0.6, 0.5)).on_lerp(pause_opacity).set_playing(True).set_unscaled(True)

        
        spacing = 400

        restart_text = GameObject("Restart text")
        restart_spr = restart_text.add_component(SpriteRenderer("restart_text.png"))
        restart_spr.apply_camera_scaling = False
        restart_spr.layer = 10001
        restart_text.transform.scale = Vec2(281, 74) * 0.8
        start_restart_pos = Vec2(screen_center.x - spacing, GameRenderer.height + restart_text.transform.scale.y * 0.5)
        target_restart_pos = Vec2(screen_center.x - spacing, screen_center.y + 200)
        restart_text.transform.position = start_restart_pos

        def restart_pos(v):
            restart_text.transform.position = v

        def reload_scene(_):
            SceneManager.load_scene(current_scene)

        restart_text.add_component(Lerp(start_restart_pos, target_restart_pos, 0.6, 1, Easing.ease_out_back)).on_lerp(restart_pos).set_playing(True).set_unscaled(True)

        restart_btn = restart_text.add_component(Button())
        restart_hover = restart_text.add_component(HoverEffect(1.2, 0.1))
        restart_btn.on_click.add_listener(reload_scene)
        restart_btn.on_hover_enter.add_listener(restart_hover.on_hover_enter)
        restart_btn.on_hover_exit.add_listener(restart_hover.on_hover_exit)

        resume_text = GameObject("Next text")
        resume_spr = resume_text.add_component(SpriteRenderer("resume.png"))
        resume_spr.apply_camera_scaling = False
        resume_spr.layer = 10001
        resume_text.transform.scale = Vec2(309, 82) * 0.8
        start_resume_pos = Vec2(screen_center.x, GameRenderer.height + resume_text.transform.scale.y * 0.5)
        target_resume_pos = Vec2(screen_center.x, screen_center.y + 200)
        resume_text.transform.position = start_resume_pos

        def resume_pos(v):
            resume_text.transform.position = v

        resume_text.add_component(Lerp(start_resume_pos, target_resume_pos, 0.6, 1.3, Easing.ease_out_back)).on_lerp(resume_pos).set_playing(True).set_unscaled(True)
        resume_btn = resume_text.add_component(Button())
        self.unpause_button = resume_btn
        resume_hover = resume_text.add_component(HoverEffect(1.2, 0.1))

        resume_btn.on_hover_enter.add_listener(resume_hover.on_hover_enter)
        resume_btn.on_hover_exit.add_listener(resume_hover.on_hover_exit)


        mainmenu_text = GameObject("Next text")
        mainmenu_spr = mainmenu_text.add_component(SpriteRenderer("main_menu_text.png"))
        mainmenu_spr.apply_camera_scaling = False
        mainmenu_spr.layer = 10001
        mainmenu_text.transform.scale = Vec2(400, 74) * 0.8
        start_mainmenu_pos = Vec2(screen_center.x + spacing, GameRenderer.height + mainmenu_text.transform.scale.y * 0.5)
        target_mainmenu_pos = Vec2(screen_center.x + spacing, screen_center.y + 200)
        mainmenu_text.transform.position = start_mainmenu_pos

        def mainmenu_pos(v):
            mainmenu_text.transform.position = v

        def mainmenu_scene(_):
            from final.mainmenu import MainMenuScene
            SceneManager.load_scene(MainMenuScene("Main Menu"))   

        def reset_poll(_):
            self.poll_inputs = True


        mainmenu_text.add_component(Lerp(start_mainmenu_pos, target_mainmenu_pos, 0.6, 1.6, Easing.ease_out_back)).on_lerp(mainmenu_pos).set_playing(True).set_unscaled(True).on_complete(reset_poll)


        mainmenu_btn = mainmenu_text.add_component(Button())
        mainmenu_hover = mainmenu_text.add_component(HoverEffect(1.2, 0.1))
        mainmenu_btn.on_click.add_listener(mainmenu_scene)
        mainmenu_btn.on_hover_enter.add_listener(mainmenu_hover.on_hover_enter)
        mainmenu_btn.on_hover_exit.add_listener(mainmenu_hover.on_hover_exit)


        def on_resume(_):
            self.poll_inputs = False
            self.paused = False
            background_lerp.a = 0.7
            background_lerp.b = 0
            background_lerp.time = 0.4

            start_pause_scale = pause_text.transform.scale + Vec2()
            start_restart_scale = restart_text.transform.scale + Vec2()
            start_resume_scale = resume_text.transform.scale + Vec2()
            start_mainmenu_scale = mainmenu_text.transform.scale + Vec2()

            def restart_scale(v):
                restart_text.transform.scale = v

            def resume_scale(v):
                resume_text.transform.scale = v

            def mainmenu_scale(v):
                mainmenu_text.transform.scale = v

            background_lerp.set_playing(True)
            pause_lerp = pause_text.add_component(Lerp(start_pause_scale, Vec2(0.001, 0.001), 0.4, 0, Easing.ease_in_back)).on_lerp(pause_scale).set_playing(True).set_unscaled(True).on_complete(reset_poll)
            restart_text.add_component(Lerp(start_restart_scale, Vec2(0.001, 0.001), 0.4, 0, Easing.ease_in_back)).on_lerp(restart_scale).set_playing(True).set_unscaled(True)
            resume_text.add_component(Lerp(start_resume_scale, Vec2(0.001, 0.001), 0.4, 0, Easing.ease_in_back)).on_lerp(resume_scale).set_playing(True).set_unscaled(True)
            mainmenu_text.add_component(Lerp(start_mainmenu_scale, Vec2(0.001, 0.001), 0.4, 0, Easing.ease_in_back)).on_lerp(mainmenu_scale).set_playing(True).set_unscaled(True)

            def remove_pausescreen(_):
                Time.time_scale = 1.0
                background.destroy()
                pause_text.destroy()
                restart_text.destroy()
                resume_text.destroy()
                mainmenu_text.destroy()

            pause_lerp.on_complete(remove_pausescreen)
            

        resume_btn.on_click.add_listener(on_resume)
        


    def unpause(self):
        self.poll_inputs = False
        self.unpause_button.on_click.invoke()
        
        