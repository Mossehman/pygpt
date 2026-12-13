from core.scene import Scene
from core.gameobject import GameObject
from core.vec2 import Vec2

from core.components.spriterenderer import SpriteRenderer

from enginetest.charactermovement import CharacterMovement

class TestScene(Scene):

    def on_load(self):
        test_go = GameObject("Test GO")
        test_go.add_component(SpriteRenderer("otter.png"))
        test_go.transform.position = self.camera.game_object.transform.position
        test_go.transform.scale = Vec2(100, 100)
        test_go.add_component(CharacterMovement(2000))