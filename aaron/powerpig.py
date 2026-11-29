from aaron.pig import Pig
from core.gameobject import GameObject
from aaron.barrier import Barrier
from components.circlecollider import CircleCollider
from components.collider import Collider
from components.spriterenderer import SpriteRenderer
from aaron.barriervfx import BarrierVFX

class PowerPig(Pig):
    def __init__(self, radius, enabled=True):
        super().__init__(enabled)
        self.barrier = None
        self.radius = radius
    def prayer(self):
        barrier = GameObject("Barrier")
        # barrier.add_component(SpriteRenderer("boom.png"))
        b = barrier.add_component(Barrier(self.radius))
        barrier.transform.position = self.game_object.transform.position
        barrier.transform.scale.x = self.radius
        barrier.transform.scale.y = self.radius
        
        barrier.add_component(CircleCollider(0.5))
        barrier.get_component(Collider).trigger = True
        barrier.get_component(Collider).collider_layer = "barrier"
        self.barrier = barrier

        barrier_vfx = GameObject("Barrier VFX")
        barrier_vfx.transform.scale = barrier.transform.scale
        barrier_spr = barrier_vfx.add_component(SpriteRenderer("whitecircle.png"))
        barrier_spr.color = [0, 200, 255]
        barrier_spr.opacity = 0.5
        barrier_spr.layer = 100
        barrier_component = barrier_vfx.add_component(BarrierVFX(0,  barrier.transform.scale))
        barrier_component.sprite = barrier_spr
        b.barrier_effects.append(barrier_vfx)

        barrier_vfx = GameObject("Barrier VFX")
        barrier_vfx.transform.scale = barrier.transform.scale
        barrier_spr = barrier_vfx.add_component(SpriteRenderer("whitecircle.png"))
        barrier_spr.color = [0, 200, 255]
        barrier_spr.opacity = 0.5
        barrier_spr.layer = 100
        barrier_component = barrier_vfx.add_component(BarrierVFX(0.5,  barrier.transform.scale))
        barrier_component.sprite = barrier_spr
        b.barrier_effects.append(barrier_vfx)


    def on_destroy(self):
        self.barrier.destroy()
    
    def start(self, params=None):
        super().start(params)
        self.prayer()

    def update(self, params=None):
        self.barrier.transform.position = self.game_object.transform.position