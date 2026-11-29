from core.component import Component
from utility.vec2 import Vec2
from components.rigidbody import Rigidbody
from components.collider import Collider
from components.spriterenderer import SpriteRenderer
from core.gameobject import GameObject
from aaron.barriervfx import BarrierVFX

class Barrier(Component):
    def __init__(self, radius):
        super().__init__(True)
        self.radius = radius
        self.barrier_effects = []


    def on_destroy(self):
        for vfx in self.barrier_effects:
            vfx.destroy()
        

    def update(self, params=None):
        for vfx in self.barrier_effects:
            vfx.transform.position = self.game_object.transform.position

    def on_trigger(self, params=None):
        collider_to_test = params
        rb = collider_to_test.game_object.get_component(Rigidbody)
        if (rb is None):
            return
        rb.add_force((rb.game_object.transform.position - self.game_object.transform.position).normalize() * 500000)
