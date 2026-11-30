import math
from utility.vec2 import Vec2
from components.rigidbody import Rigidbody
from core.component import Component
from components.spriterenderer import SpriteRenderer
from core.audioplayer import AudioPlayer
from core.time import Time
from utility.mousemanager import MouseManager
from core.eventhandler import AppEvent

class Bird(Component):
    def __init__(self, x, y):
        super().__init__(True)
        self.start_position = Vec2(x, y)
        self.launched = False # bird not launched yet
        self.used_ability = False
        self.alive = True
        self.launch_audio = None
        self.death_event = AppEvent()
        self.death_time = 3
        self.elapsed_time = 0
    
    def awake(self, params=None):
        self.rb = self.game_object.get_component(Rigidbody) # Cache the rigidbody

       
    def reset_pos(self):
        attached_gameobject = self.game_object # -> This gets us the game object that contains this component
        transform = attached_gameobject.transform
        transform.position = self.start_position
        self.my_pos = transform.position

    def update(self, params=None):
        if self.alive is False:
            self.elapsed_time += Time.get_deltatime()
            if (self.elapsed_time >= self.death_time):
                self.death_event.invoke()
                self.game_object.destroy()
        elif self.launched and self.used_ability == False:
            self.passive()
            if MouseManager.mouse_down():
                self.ability()
                self.used_ability = True

    def on_dead(self):
        self.death_event.invoke()
        return

    # for any bird passive ability
    def passive(self):
        return

    # for the bird click skill
    def ability(self):
        return

    def on_collision(self, params=None):
        if self.launched == True:
            self.alive = False

    def on_launch(self):
        if self.launch_audio == None:
            AudioPlayer.play_sound("audio/birdlaunch.wav")
        else:
            AudioPlayer.play_sound(self.launch_audio)
        return


    
class Red(Bird):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.speed_boost = 150000

    def ability(self):
        dir = self.rb.velocity.normalize()
        self.rb.add_impulse(dir * self.speed_boost)