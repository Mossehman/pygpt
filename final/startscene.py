from core.scene import Scene
from core.gameobject import GameObject
from core.gamerenderer import GameRenderer
from core.scenemanager import SceneManager
from components.spriterenderer import SpriteRenderer
from utility.assetloader import AssetLoader
from utility.vec2 import Vec2

from aaron.lerpcomponent import Lerp

from final.mainmenu import MainMenuScene

class StartScene(Scene):

    def __init__(self, name):
        super().__init__(name)

    def on_load(self):
        AssetLoader.assets_folder = "normalassets"
        GameRenderer.set_backdrop(AssetLoader.load_image("black_pixel.png"))
        starting_text = GameObject("Starting Text")
        starting_text_sprite = starting_text.add_component(SpriteRenderer("starting_text.png"))
        starting_text_sprite.opacity = 0
        starting_text.transform.scale = Vec2(590, 70)

        lerp_obj = GameObject("Lerp")

        def set_opacity(f):
            starting_text_sprite.opacity = f

        load_scene = lambda _ : SceneManager.load_scene(MainMenuScene("Main Menu scene"))

        l1 = lerp_obj.add_component(Lerp(0.0, 1.0, 0.8, 2)).on_lerp(set_opacity).set_playing(True)
        l2 = lerp_obj.add_component(Lerp(1.0, -1.0, 0.8, 2)).on_lerp(set_opacity).on_complete(load_scene)
        play_next = lambda _ : l2.set_playing(True)
        _ = l1.on_complete(play_next)

        