from core.component import Component
from core.utility.mousemanager import MouseManager
from core.components.spriterenderer import SpriteRenderer
from core.eventhandler import AppEvent
from core.utility.vec2 import Vec2

class Button(Component):
    def __init__(self, enabled=True):
        super().__init__(enabled)
        self.on_hover_enter = AppEvent()
        self.on_hover_exit = AppEvent()
        self.on_click = AppEvent()

        self.is_hovering = False
        self.can_click = True
        self.use_release = False
        self.use_hold = False

        self.sprite = None

    def start(self, params=None):
        self.sprite = self.game_object.get_component(SpriteRenderer)

    def update(self, params=None):
        mousePos = MouseManager.mouse_pos()
        rect = self.sprite.rect
        if (rect is None or self.can_click == False):
            return

        hoveringState = rect.collidepoint(mousePos.x, mousePos.y)

        if (hoveringState == True and self.is_hovering == False):
            self.is_hovering = True
            self.on_hover_enter.invoke()
        elif (hoveringState == False and self.is_hovering == True):
            self.is_hovering = False
            self.on_hover_exit.invoke()

        if (self.is_hovering == True and MouseManager.mouse_buttons[0] == True):
            if ((self.use_release == True and MouseManager.mouse_up()) or (self.use_release == False and MouseManager.mouse_down()) or (self.use_hold and MouseManager.mouse_held)):
                self.on_click.invoke()

    def on_destroy(self):
        self.on_hover_enter.clear_listeners()
        self.on_hover_exit.clear_listeners()
        self.on_click.clear_listeners()