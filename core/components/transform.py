import math

from core.component import Component
from core.vec2 import Vec2

class Transform(Component):

    def __init__(self, enabled=True):
        super().__init__(enabled)
        self.local_position = Vec2(0, 0)
        self.position = Vec2(0, 0)
        self.render_position = None
        self.local_scale = Vec2(1, 1)
        self.scale = Vec2(1, 1)
        self.render_scale = Vec2(1, 1)
        self.rotation = 0 # Rotation angle between 0-360
        self.render_rotation = None # Rotation angle between 0-360
        self.hierarchy = [] # List of child transforms


    def get_render_pos(self):
        if (self.render_position is None):
            return self.position

        return self.render_position


    def get_render_rotation(self):
        if (self.render_rotation is None):
            return self.rotation
        
        return self.render_rotation

    def transform_point(self, p):
        x = p.x * self.scale.x
        y = p.y * self.scale.y

        angle = math.radians(self.rotation)
        cosine = math.cos(angle)
        sine = math.sin(angle)

        old_x = x
        x = old_x * cosine + y * sine
        y = -old_x * sine + y * cosine

        return Vec2(x + self.position.x, y + self.position.y)


    def late_update(self, params=None):
        for t in self.hierarchy:
            t.scale.x = self.scale.x * t.local_scale.x
            t.scale.y = self.scale.y * t.local_scale.y
            t.position = self.transform_point(t.local_position)
            t.rotation = self.rotation
    