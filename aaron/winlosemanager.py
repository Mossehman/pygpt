from core.component import Component
from core.eventhandler import AppEvent
from core.gamerenderer import GameRenderer
from core.gameobject import GameObject
from core.eventhandler import AppEvent
from core.scenemanager import SceneManager
from core.scene import Scene
from core.time import Time

from components.spriterenderer import SpriteRenderer
from components.button import Button

from utility.vec2 import Vec2
import utility.easing as Easing

from aaron.lerpcomponent import Lerp
from aaron.hovereffect import HoverEffect

class WinLoseManager(Component):
    def __init__(self, next_scene:Scene, current_scene:Scene, enabled=True):
        super().__init__(enabled)
        self.all_pigs_dead = False
        self.all_birds_dead = False
        self.on_win = AppEvent()
        self.on_lose = AppEvent()
        self.show_ui = False
        self.next_scene = next_scene
        self.current_scene = current_scene


    def update(self, params=None):
        if (self.show_ui == True):
            return

        if (self.all_pigs_dead):
            self.show_win_ui(self.next_scene, self.current_scene)
            self.on_win.invoke()
            self.show_ui = True
        elif (self.all_birds_dead):
            self.show_lose_ui(self.current_scene)
            self.on_lose.invoke()
            self.show_ui = True


    def show_win_ui(self, next_scene, current_scene):
        screen_center = Vec2(GameRenderer.width * 0.5, GameRenderer.height * 0.5)

        # Time.time_scale = 0.0
        background = GameObject("Background")
        background_spr = background.add_component(SpriteRenderer("black_pixel.png"))
        background_spr.opacity = 0
        background_spr.apply_camera_scaling = False
        background_spr.layer = 10000
        background.transform.position = screen_center
        background.transform.scale = Vec2(GameRenderer.width, GameRenderer.height)

        def background_opacity(f):
            background_spr.opacity = f

        background.add_component(Lerp(0, 0.7, 0.4)).on_lerp(background_opacity).set_playing(True).set_unscaled(True)


        win_text = GameObject("Win text")
        win_spr = win_text.add_component(SpriteRenderer("you_win_text.png"))
        win_spr.opacity = 0
        win_spr.apply_camera_scaling = False
        win_spr.layer = 10001
        win_text.transform.position = screen_center
        target_scale = Vec2(336, 74) * 1.2
        start_scale = target_scale * 10

        def win_scale(v):
            win_text.transform.scale = v
            print(v)

        def win_opacity(f):
            win_spr.opacity = f

        win_text.add_component(Lerp(start_scale, target_scale, 0.6, 0.5, Easing.ease_in_circ)).on_lerp(win_scale).set_playing(True).set_unscaled(True)
        win_text.add_component(Lerp(0, 1, 0.6, 0.5)).on_lerp(win_opacity).set_playing(True).set_unscaled(True)

        
        spacing = 400 if next_scene is not None else 200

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


        if (next_scene is not None):
            next_text = GameObject("Next text")
            next_spr = next_text.add_component(SpriteRenderer("next_stage_text.png"))
            next_spr.apply_camera_scaling = False
            next_spr.layer = 10001
            next_text.transform.scale = Vec2(398, 74) * 0.8
            start_next_pos = Vec2(screen_center.x, GameRenderer.height + next_text.transform.scale.y * 0.5)
            target_next_pos = Vec2(screen_center.x, screen_center.y + 200)
            next_text.transform.position = start_next_pos

            def next_pos(v):
                next_text.transform.position = v

            def load_next(_):
                SceneManager.load_scene(next_scene)

            next_text.add_component(Lerp(start_next_pos, target_next_pos, 0.6, 1.3, Easing.ease_out_back)).on_lerp(next_pos).set_playing(True).set_unscaled(True)
            next_btn = next_text.add_component(Button())
            next_hover = next_text.add_component(HoverEffect(1.2, 0.1))
            next_btn.on_click.add_listener(load_next)
            next_btn.on_hover_enter.add_listener(next_hover.on_hover_enter)
            next_btn.on_hover_exit.add_listener(next_hover.on_hover_exit)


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

        mainmenu_text.add_component(Lerp(start_mainmenu_pos, target_mainmenu_pos, 0.6, 1.6, Easing.ease_out_back)).on_lerp(mainmenu_pos).set_playing(True).set_unscaled(True)


        mainmenu_btn = mainmenu_text.add_component(Button())
        mainmenu_hover = mainmenu_text.add_component(HoverEffect(1.2, 0.1))
        mainmenu_btn.on_click.add_listener(mainmenu_scene)
        mainmenu_btn.on_hover_enter.add_listener(mainmenu_hover.on_hover_enter)
        mainmenu_btn.on_hover_exit.add_listener(mainmenu_hover.on_hover_exit)


    def show_lose_ui(self, current_scene:Scene):
            screen_center = Vec2(GameRenderer.width * 0.5, GameRenderer.height * 0.5)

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

            background.add_component(Lerp(0, 0.7, 0.4)).on_lerp(background_opacity).set_playing(True).set_unscaled(True)


            win_text = GameObject("Lose text")
            win_spr = win_text.add_component(SpriteRenderer("you_lost_text.png"))
            win_spr.opacity = 0
            win_spr.apply_camera_scaling = False
            win_spr.layer = 10001
            win_text.transform.position = screen_center
            target_scale = Vec2(336, 74) * 1.2
            start_scale = target_scale * 1.5

            def win_scale(v):
                win_text.transform.scale = v

            def win_opacity(f):
                win_spr.opacity = f

            win_text.add_component(Lerp(start_scale, target_scale, 0.6, 0.5, Easing.ease_in_circ)).on_lerp(win_scale).set_playing(True).set_unscaled(True)
            win_text.add_component(Lerp(0, 1, 0.6, 0.5)).on_lerp(win_opacity).set_playing(True).set_unscaled(True)

            
            spacing = 200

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

            mainmenu_text.add_component(Lerp(start_mainmenu_pos, target_mainmenu_pos, 0.6, 1.6, Easing.ease_out_back)).on_lerp(mainmenu_pos).set_playing(True).set_unscaled(True)


            mainmenu_btn = mainmenu_text.add_component(Button())
            mainmenu_hover = mainmenu_text.add_component(HoverEffect(1.2, 0.1))
            mainmenu_btn.on_click.add_listener(mainmenu_scene)
            mainmenu_btn.on_hover_enter.add_listener(mainmenu_hover.on_hover_enter)
            mainmenu_btn.on_hover_exit.add_listener(mainmenu_hover.on_hover_exit)


    def on_destroy(self):
        self.on_win.clear_listeners()
        self.on_lose.clear_listeners()
        
        