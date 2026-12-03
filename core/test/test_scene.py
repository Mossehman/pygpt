from core.scene import Scene
from core.gameobject import GameObject
from core.test.print_component import PrintComponent
from core.components.spriterenderer import SpriteRenderer
from core.components.polygoncollider import PolygonCollider
from core.components.collider import Collider
from core.components.circlecollider import CircleCollider
from core.components.rigidbody import Rigidbody
from core.test.testmovement import TestMovement
from core.utility.vec2 import Vec2
from core.gamerenderer import GameRenderer
from core.utility.assetloader import AssetLoader

class TestScene(Scene):
    def __init__(self, name):
        super().__init__(name)

    def on_load(self):
        pass

        

        