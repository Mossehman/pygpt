from core.component import Component
from core.utility.inputmanager import InputManager
from core.time import Time
from core.vec2 import Vec2

class CharacterMovement(Component):

    def __init__(self, speed, enabled=True):
        super().__init__(enabled)
        self.speed = speed
        self.move_dir = Vec2()

    def update(self, params=None):
        if InputManager.key_held('w'):
            self.move_dir.y -= 1
        if InputManager.key_held('s'):
            self.move_dir.y += 1
        if InputManager.key_held('a'):
            self.move_dir.x -= 1
        if InputManager.key_held('d'):
            self.move_dir.x += 1

        self.game_object.transform.position += self.move_dir.normalize() * self.speed * Time.get_deltatime()
        self.move_dir = Vec2()
