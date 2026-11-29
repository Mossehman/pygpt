from core.scene import Scene
from core.gameobject import GameObject
from core.gamerenderer import GameRenderer
from core.scenemanager import SceneManager
from core.audioplayer import AudioPlayer
from core.time import Time
from components.spriterenderer import SpriteRenderer
from components.button import Button
from utility.assetloader import AssetLoader
from utility.vec2 import Vec2
import utility.easing as Easing

from aaron.lerpcomponent import Lerp

class SettingsScene(Scene):

    def __init__(self, name):
        super().__init__(name)

    def on_load(self):
        Time.time_scale = 0.0
        screen_center = Vec2(GameRenderer.width / 2, GameRenderer.height / 2)

        bg = GameObject("Background")
        bg_sprite = bg.add_component(SpriteRenderer("black_pixel.png"))
        bg_sprite.apply_camera_scaling = False
        bg.transform.scale = Vec2(GameRenderer.width, GameRenderer.height) 
        bg.transform.position = screen_center
        

        bg_sprite.opacity = 0.0
        def set_bg_opacity(f):
            bg_sprite.opacity = f
        bg.add_component(Lerp(0.0, 0.7, 0.5)).on_lerp(set_bg_opacity).set_playing(True).set_unscaled(True)

        settings_bg = GameObject("Settings Background")
        settings_bg.add_component(SpriteRenderer("menu_ui_bg.png")).color = [155, 173, 183]
        settings_bg.transform.scale = Vec2(GameRenderer.width, GameRenderer.height) * 0.8
        starting_y = GameRenderer.height + settings_bg.transform.scale.y * 0.5
        target_y = 0
        settings_bg.transform.position.y = starting_y

        def move_settings_bg(f):
            settings_bg.transform.position.y = f
        settings_bg.add_component(Lerp(starting_y, target_y, 0.5, 0, Easing.ease_in_out_circ)).set_unscaled(True).set_playing(True).on_lerp(move_settings_bg)

        settings_wh_ratio = settings_bg.transform.scale.x / settings_bg.transform.scale.y
        settings_hw_ratio = settings_bg.transform.scale.y / settings_bg.transform.scale.x


        music_text = GameObject("Music text")
        music_text.add_component(SpriteRenderer("music_vol_text.png"))
        music_text.transform.local_scale = Vec2(0.2, 0.06)
        music_text.transform.local_position = Vec2(-0.35, -0.4)
        settings_bg.transform.hierarchy.append(music_text.transform)

        sfx_text = GameObject("SFX text")
        sfx_text.add_component(SpriteRenderer("sfx_vol_text.png"))
        sfx_text.transform.local_scale = Vec2(0.175, 0.06)
        sfx_text.transform.local_position = Vec2(-0.365, 0)
        settings_bg.transform.hierarchy.append(sfx_text.transform)


        index = int(AudioPlayer.music_volume * 10)

        music_vol = GameObject("Music Volume")
        music_vol.add_component(SpriteRenderer(f"numbers/{index}.png"))
        music_vol.transform.local_scale = Vec2(0.068571428571, 0.1 * settings_wh_ratio)
        target_scale = Vec2(0.068571428571, 0.1 * settings_wh_ratio)
        start_scale = target_scale * 1.2

        def set_music_scale(f):
            music_vol.transform.local_scale = f
        music_vol.add_component(Lerp(start_scale, target_scale, 0.2, 0, Easing.ease_out_circ)).on_lerp(set_music_scale)
        music_vol.transform.local_position.y = -0.2
        settings_bg.transform.hierarchy.append(music_vol.transform)

        music_up = GameObject("Music Volume")
        music_up.add_component(SpriteRenderer("numbers/plus.png"))
        music_up.transform.local_scale = Vec2(0.05, 0.05 * settings_wh_ratio)
        music_up.transform.local_position.y = -0.2
        music_up.transform.local_position.x = -0.12
        settings_bg.transform.hierarchy.append(music_up.transform)

        music_down = GameObject("Music Volume")
        music_down.add_component(SpriteRenderer("numbers/minus.png"))
        music_down.transform.local_scale = Vec2(0.05, 0.035 * settings_wh_ratio)
        music_down.transform.local_position.y = -0.2
        music_down.transform.local_position.x = +0.12
        settings_bg.transform.hierarchy.append(music_down.transform)

        music_up_btn = music_up.add_component(Button())
        music_down_btn = music_down.add_component(Button())
        def up_music(_):
            AudioPlayer.set_music_volume(min(AudioPlayer.music_volume + 0.1, 1.0))
            index = int((AudioPlayer.music_volume * 10) // 1)
            music_vol.get_component(SpriteRenderer).set_image_path(f"numbers/{index}.png")
            lerp = music_vol.get_component(Lerp)
            target_scale = Vec2(0.068571428571, 0.1 * settings_wh_ratio)
            if (index >= 10):
                target_scale.x *= 2

            music_vol.transform.local_scale = target_scale
            start_scale = target_scale * 1.2
            lerp.a = start_scale
            lerp.b = target_scale
            lerp.set_playing(True, True)

        def lower_music(_):
            AudioPlayer.set_music_volume(max(AudioPlayer.music_volume - 0.1, 0.0))
            index = int((AudioPlayer.music_volume * 10) // 1)
            music_vol.get_component(SpriteRenderer).set_image_path(f"numbers/{index}.png")
            lerp = music_vol.get_component(Lerp)
            target_scale = Vec2(0.068571428571, 0.1 * settings_wh_ratio)
            
            if (index >= 10):
                target_scale.x *= 2

            music_vol.transform.local_scale = target_scale
            start_scale = target_scale * 1.2
            lerp.a = start_scale
            lerp.b = target_scale
            lerp.set_playing(True, True)


        music_up_btn.on_click.add_listener(up_music)
        music_down_btn.on_click.add_listener(lower_music)






        index = int(AudioPlayer.sfx_volume * 10)

        
        sfx_vol = GameObject("SFX Volume")
        sfx_vol.add_component(SpriteRenderer(f"numbers/{index}.png"))
        sfx_vol.transform.local_scale = Vec2(0.068571428571, 0.1 * settings_wh_ratio)
        target_scale = Vec2(0.068571428571, 0.1 * settings_wh_ratio)
        if (index >= 10):
            target_scale.x *= 2
        start_scale = target_scale * 1.2

        def set_sfx_scale(f):
            sfx_vol.transform.local_scale = f
        sfx_vol.add_component(Lerp(start_scale, target_scale, 0.2, 0, Easing.ease_out_circ)).on_lerp(set_sfx_scale)
        sfx_vol.transform.local_position.y = 0.2
        settings_bg.transform.hierarchy.append(sfx_vol.transform)

        sfx_up = GameObject("SFX Volume")
        sfx_up.add_component(SpriteRenderer("numbers/plus.png"))
        sfx_up.transform.local_scale = Vec2(0.05, 0.05 * settings_wh_ratio)
        sfx_up.transform.local_position.y = 0.2
        sfx_up.transform.local_position.x = -0.12
        settings_bg.transform.hierarchy.append(sfx_up.transform)

        sfx_down = GameObject("SFX Volume")
        sfx_down.add_component(SpriteRenderer("numbers/minus.png"))
        sfx_down.transform.local_scale = Vec2(0.05, 0.035 * settings_wh_ratio)
        sfx_down.transform.local_position.y = 0.2
        sfx_down.transform.local_position.x = +0.12
        settings_bg.transform.hierarchy.append(sfx_down.transform)

        sfx_up_btn = sfx_up.add_component(Button())
        sfx_down_btn = sfx_down.add_component(Button())
        def up_sfx(_):
            AudioPlayer.sfx_volume = min(AudioPlayer.sfx_volume + 0.1, 1.0)
            index = int((AudioPlayer.sfx_volume * 10) // 1)
            sfx_vol.get_component(SpriteRenderer).set_image_path(f"numbers/{index}.png")
            lerp = sfx_vol.get_component(Lerp)
            target_scale = Vec2(0.068571428571, 0.1 * settings_wh_ratio)
            if (index >= 10):
                target_scale.x *= 2

            sfx_vol.transform.local_scale = target_scale
            start_scale = target_scale * 1.2
            lerp.a = start_scale
            lerp.b = target_scale
            lerp.set_playing(True, True)
            AudioPlayer.play_sound("audio/button_1.wav")

        def lower_sfx(_):
            AudioPlayer.sfx_volume = (max(AudioPlayer.sfx_volume - 0.1, 0.0))
            index = int((AudioPlayer.sfx_volume * 10) // 1)
            sfx_vol.get_component(SpriteRenderer).set_image_path(f"numbers/{index}.png")
            lerp = sfx_vol.get_component(Lerp)
            target_scale = Vec2(0.068571428571, 0.1 * settings_wh_ratio)
            
            if (index >= 10):
                target_scale.x *= 2

            sfx_vol.transform.local_scale = target_scale
            start_scale = target_scale * 1.2
            lerp.a = start_scale
            lerp.b = target_scale
            lerp.set_playing(True, True)
            AudioPlayer.play_sound("audio/button_1.wav")


        sfx_up_btn.on_click.add_listener(up_sfx)
        sfx_down_btn.on_click.add_listener(lower_sfx)



        close_settings = GameObject("Close Settings")
        close_settings.add_component(SpriteRenderer("close_button.png")).apply_camera_scaling = False
        close_settings.transform.scale = Vec2(74, 68)
        anchor_point = Vec2(0.95, 0.1)
        close_settings.transform.position = Vec2(GameRenderer.width * anchor_point.x, GameRenderer.height * anchor_point.y)
        close_btn = close_settings.add_component(Button())

        def unload_settings(_):
            Time.time_scale = 1.0
            SceneManager.unload_scene("Settings")

        def on_settings_close(_):
            target_opacity = 0.0
            target_pos = settings_bg.transform.scale.y * 0.5 + GameRenderer.height

            current_opacity = bg_sprite.opacity
            current_pos = settings_bg.transform.position.x

            bg_lerp = bg.get_component(Lerp)
            bg_lerp.a = current_opacity
            bg_lerp.b = target_opacity

            ui_lerp = settings_bg.get_component(Lerp)
            ui_lerp.a = current_pos
            ui_lerp.b = target_pos

            bg_lerp.set_playing(True, True)
            ui_lerp.set_playing(True, True).on_complete(unload_settings)

        close_btn.on_click.add_listener(on_settings_close)
        





        
        
        