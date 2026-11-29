from core.scene import Scene
from core.gameobject import GameObject
from core.gamerenderer import GameRenderer
from core.audioplayer import AudioPlayer
from core.scenemanager import SceneManager
from components.spriterenderer import SpriteRenderer
from components.button import Button
from utility.assetloader import AssetLoader
from utility.vec2 import Vec2
import utility.gamerunning as gamerunning 
import utility.easing as Easing

from aaron.lerpcomponent import Lerp
from aaron.hovereffect import HoverEffect

from final.settingsscene import SettingsScene
from final.gamescene import GameScene
from core.time import Time

class MainMenuScene(Scene):

    def __init__(self, name):
        super().__init__(name)

    def on_load(self):
        Time.time_scale = 1.0
        GameRenderer.set_backdrop(AssetLoader.load_image("mainmenubg.png", None, False))
        AudioPlayer.play_bgm("audio/mainmenu.wav")
        screen_center = Vec2(GameRenderer.width / 2, GameRenderer.height / 2)

        bg = GameObject("Background")
        bg_sprite = bg.add_component(SpriteRenderer("black_pixel.png"))
        bg_sprite.apply_camera_scaling = False
        bg.transform.scale = Vec2(GameRenderer.width, GameRenderer.height) 
        bg.transform.position = screen_center

        offset = 20
        spacing = 10
        spacing_top = 50

        title_one = GameObject("Title 1")
        t1 = title_one.add_component(SpriteRenderer("title_first.png"))
        t1.layer = 1
        t1.apply_camera_scaling = False
        title_one.transform.scale = Vec2(225, 70)
        target1 = Vec2(screen_center.x - title_one.transform.scale.x * 0.5 - spacing + offset, title_one.transform.scale.y / 2 + spacing_top)
        startPos1 = Vec2(-title_one.transform.scale.x, title_one.transform.scale.y / 2 + spacing_top)
        title_one.transform.position = startPos1
        

        title_two = GameObject("Title 2")
        t2 = title_two.add_component(SpriteRenderer("title_second.png"))
        t2.layer = 1
        t2.apply_camera_scaling = False
        title_two.transform.scale = Vec2(180, 70)
        target2 = Vec2(screen_center.x + title_two.transform.scale.x * 0.5 + spacing + offset, title_two.transform.scale.y / 2 + spacing_top)
        startPos2 = Vec2(GameRenderer.width + title_two.transform.scale.x, title_two.transform.scale.y / 2 + spacing_top)
        title_two.transform.position = startPos2

        def t1_move(v):
            title_one.transform.position = v

        def t2_move(v):
            title_two.transform.position = v

        def bg_fade(f):
            bg_sprite.opacity = f

        def remove_bg(_):
            bg.destroy()

        bg_lerp = bg.add_component(Lerp(1.0, 0, 1, 1)).on_lerp(bg_fade).on_complete(remove_bg).set_unscaled(True)
        play_bg = lambda _ : bg_lerp.set_playing(True)
        
        title_one.add_component(Lerp(startPos1, target1, 0.4, 1, Easing.ease_in_expo)).on_lerp(t1_move).set_playing(True).set_unscaled(True)
        title_two.add_component(Lerp(startPos2, target2, 0.4, 1.5, Easing.ease_in_expo)).on_lerp(t2_move).set_playing(True).on_complete(play_bg).set_unscaled(True)


        start_game = lambda _ : SceneManager.load_scene(GameScene("Level 1"))

        button_start = GameObject("Start Button")
        
        start_sprite = button_start.add_component(SpriteRenderer("button_circle.png"))
        start_sprite.color = [230, 227, 108]
        start_sprite.layer = -2
        start_sprite.apply_camera_scaling = False
        button_start.transform.position = screen_center
        button_start.transform.scale = Vec2(200, 200)
        start_btn = button_start.add_component(Button())
        hover = button_start.add_component(HoverEffect(1.2, 0.4))
        start_btn.on_hover_enter.add_listener(hover.on_hover_enter)
        start_btn.on_hover_exit.add_listener(hover.on_hover_exit)
        start_btn.on_click.add_listener(start_game)


        button_logo = GameObject("Button logo")
        logo_sprite = button_logo.add_component(SpriteRenderer("icon.png"))
        logo_sprite.layer = -1
        logo_sprite.apply_camera_scaling = False
        button_logo.transform.position = button_start.transform.position
        button_logo.transform.local_scale = Vec2(0.5, 0.5)
        button_start.transform.hierarchy.append(button_logo.transform)


        button_quit = GameObject("Start Button")
        
        quit_sprite = button_quit.add_component(SpriteRenderer("button_circle.png"))
        quit_sprite.color = [230, 227, 108]
        quit_sprite.layer = -2
        quit_sprite.apply_camera_scaling = False
        button_quit.transform.scale = Vec2(150, 150)
        button_quit.transform.position = screen_center + Vec2(250, 0)
        quit_btn = button_quit.add_component(Button())
        hover = button_quit.add_component(HoverEffect(1.2, 0.4))
        quit_btn.on_hover_enter.add_listener(hover.on_hover_enter)
        quit_btn.on_hover_exit.add_listener(hover.on_hover_exit)

        def quit(_):
            gamerunning.is_game_running = False

        quit_btn.on_click.add_listener(quit)


        quit_logo = GameObject("Button logo")
        logo_sprite = quit_logo.add_component(SpriteRenderer("quit_icon.png"))
        logo_sprite.layer = -1
        logo_sprite.apply_camera_scaling = False
        quit_logo.transform.position = button_quit.transform.position
        quit_logo.transform.local_position = Vec2(0.05, 0)
        quit_logo.transform.local_scale = Vec2(0.5, 0.5)
        button_quit.transform.hierarchy.append(quit_logo.transform)




        button_settings = GameObject("Settings Button")
        
        settings_sprite = button_settings.add_component(SpriteRenderer("button_circle.png"))
        settings_sprite.color = [230, 227, 108]
        settings_sprite.layer = -2
        settings_sprite.apply_camera_scaling = False
        button_settings.transform.scale = Vec2(150, 150)
        button_settings.transform.position = screen_center - Vec2(250, 0)
        settings_btn = button_settings.add_component(Button())
        hover = button_settings.add_component(HoverEffect(1.2, 0.4))
        settings_btn.on_hover_enter.add_listener(hover.on_hover_enter)
        settings_btn.on_hover_exit.add_listener(hover.on_hover_exit)


        def unload_settings(_):
            quit_btn.can_click = True
            start_btn.can_click = True
            settings_btn.can_click = True

        def load_settings(_):
            settings = SettingsScene("Settings")
            settings.unload_event.add_listener(unload_settings)

            SceneManager.load_scene(settings, True)
            quit_btn.can_click = False
            start_btn.can_click = False
            settings_btn.can_click = False

        settings_btn.on_click.add_listener(load_settings)

        settings_logo = GameObject("Button logo")
        settings_sprite = settings_logo.add_component(SpriteRenderer("settings_icon.png"))
        settings_sprite.layer = -1
        settings_sprite.apply_camera_scaling = False
        settings_logo.transform.position = button_settings.transform.position
        settings_logo.transform.local_scale = Vec2(0.5, 0.5)
        button_settings.transform.hierarchy.append(settings_logo.transform)
        