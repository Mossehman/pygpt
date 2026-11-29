from core.component import Component
from core.eventhandler import AppEvent
from core.time import Time
import utility.easing as Easing

class Lerp(Component):
    def __init__(self, a, b, time, delay=0.0, easing=Easing.linear, enabled=True):
        super().__init__(enabled)
        self.__on_lerp = AppEvent()
        self.__on_complete = AppEvent()
        self.__elapsed_time = 0.0
        self.a = a
        self.b = b
        self.time = time
        self.__playing = False
        self.delay = delay
        self.current = None
        self.__easing = easing
        self.use_unscaled = False

    def set_unscaled(self, use_unscaled):
        self.use_unscaled = use_unscaled
        return self

    @staticmethod
    def lerp(a, b, t):
        return (a * (1 - t)) + (b * t)

    def set_playing(self, playing, reset=False):
        self.__elapsed_time = 0.0 if reset else self.__elapsed_time
        self.__playing = playing
        return self


    def update(self, params=None):
        if (self.__playing == False):
            return
        
        time_diff = Time.get_deltatime() if not self.use_unscaled else Time.get_deltatime_unscaled()
        self.__elapsed_time += time_diff
        if (self.__elapsed_time < self.delay):
            return

        t = (self.__elapsed_time - self.delay) / self.time
        if (t > 1.0):
            t = 1.0
            self.__playing = False
            self.__on_complete.invoke()

        self.current = Lerp.lerp(self.a, self.b, self.__easing(t))
        self.__on_lerp.invoke(self.current)
        


    def on_lerp(self, func):
        self.__on_lerp.add_listener(func)
        return self

    def on_complete(self, func):
        self.__on_complete.add_listener(func)
        return self

    def on_destroy(self):
        self.__on_lerp.clear_listeners()
        self.__on_complete.clear_listeners()