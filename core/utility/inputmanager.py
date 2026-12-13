import pygame

# Static class for getting user input
class InputManager:

    # Simple cache for converting char characters to pygame
    __key_to_pygame = {
        'a': pygame.K_a,
        'b': pygame.K_b,
        'c': pygame.K_c,
        'd': pygame.K_d,
        'e': pygame.K_e,
        'f': pygame.K_f,
        'g': pygame.K_g,
        'h': pygame.K_h,
        'i': pygame.K_i,
        'j': pygame.K_j,
        'k': pygame.K_k,
        'l': pygame.K_l,
        'm': pygame.K_m,
        'n': pygame.K_n,
        'o': pygame.K_o,
        'p': pygame.K_p,
        'q': pygame.K_q,
        'r': pygame.K_r,
        's': pygame.K_s,
        't': pygame.K_t,
        'u': pygame.K_v,
        'w': pygame.K_w,
        'x': pygame.K_x,
        'y': pygame.K_y,
        'z': pygame.K_z,
        '1': pygame.K_1,
        '2': pygame.K_2,
        '3': pygame.K_3,
        '4': pygame.K_4,
        '5': pygame.K_5,
        '6': pygame.K_6,
        '7': pygame.K_7,
        '8': pygame.K_8,
        '9': pygame.K_9,
        '0': pygame.K_0,

        'esc': pygame.K_ESCAPE,
        'escape': pygame.K_ESCAPE,
        'shift': pygame.K_LSHIFT,
        'rshift': pygame.K_RSHIFT,
        'enter': pygame.K_KP_ENTER,
        'ctrl': pygame.K_LCTRL,
        'rctrl': pygame.K_RCTRL,
        'tab': pygame.K_TAB
    }

    pressed_inputs = set()
    held_inputs = set()
    released_inputs = set()

    @staticmethod
    def initialise():
        InputManager.pressed_inputs.clear()
        InputManager.released_inputs.clear()

    @staticmethod
    def poll_events(event):
        if (event.type == pygame.KEYDOWN):
            InputManager.pressed_inputs.add(event.key)
            InputManager.held_inputs.add(event.key)
        elif (event.type == pygame.KEYUP):
            InputManager.released_inputs.add(event.key)
            InputManager.held_inputs.discard(event.key)

        return
    
    @staticmethod
    def key_pressed(key):
        """Static method for reading whether a keyboard button is first pressed
        Args:
            key: takes in a string input or a pygame key (eg: pygame.K_w) for the key to check against
        """
        return key.lower() in InputManager.__key_to_pygame and InputManager.__key_to_pygame[key.lower()] in InputManager.pressed_inputs  if isinstance(key, str) else key in InputManager.pressed_inputs

    @staticmethod
    def key_held(key):
        """Static method for reading whether a keyboard button is being held down
        Args:
            key: takes in a string input or a pygame key (eg: pygame.K_w) for the key to check against
        """
        return key.lower() in InputManager.__key_to_pygame and InputManager.__key_to_pygame[key.lower()] in InputManager.held_inputs if isinstance(key, str) else key in InputManager.held_inputs

    @staticmethod
    def key_released(key):
        """Static method for reading whether a keyboard button that was previously held is released
        Args:
            key: takes in a string input or a pygame key (eg: pygame.K_w) for the key to check against
        """
        return key.lower() in InputManager.__key_to_pygame and InputManager.__key_to_pygame[key.lower()] in InputManager.released_inputs if isinstance(key, str) else key in InputManager.released_inputs