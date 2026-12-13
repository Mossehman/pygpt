# Quickstart Guide
This is a beginner friendly guide on getting started with Components!

By the end of this quickstart, we should have a simple **Player Controller** the reacts to WASD inputs.

- [Scene Setup](#step-1---scene-setup)
- [Rendering](#step-2---drawing-a-sprite)
- [Custom Components part 1](#step-3---moving-our-sprite-part-12)
- [Custom Components part 2](#step-4---moving-our-sprite-part-22)
- [Game Dev Intricacies](#step-5---game-dev-intricacies-optional-but-useful)

## Step 1 - Scene Setup

We'll need to first create and load a Game Scene. When first starting a Game Project, we need to create a new ```Application``` class

<br>

```my_app.py```
``` py
from core.application import Application # Import your modules

class MyApp(Application):

    # We will be overriding this function to load our starting game scene
    def start(self):
        pass
```

To load a Game Scene, we need a game scene to load! Create a new ```Scene``` class too!

<br>

```my_scene.py```
``` py
from core.scene import Scene # Import your modules

class MyScene(Scene):

    # Ensure your constructor is defined!
    def __init__(self, name):
        super().__init__(name)

    # We will be overriding this function later on too!
    def on_load(self):
        pass
```

Now let's load this game scene at the start of our App. We can use the ```SceneManager``` for this.

<br>

```my_app.py```
``` py
from core.application import Application
from core.scenemanager import SceneManager # Import your scene manager!!
from tutorial.myscene import MyScene # Import your scene too (replace the "tutorial" module with your actual file directory)

class MyApp(Application):

    # This function runs when our app is first opened, so we load our starting game scene
    def start(self):
        SceneManager.load(MyScene("Starting Scene")) # Create a Scene Object, give it a name too! Then we load it via the Scene Manager
```

HOWEVER, our Custom App doesn't even run yet. ![suiseisad](../assets/suisei-sad.gif)

For that, we need to edit the ```Application``` class used in ```main.py```

<br>

```main.py```
```py
import sys
import pygame
from tutorial.myapp import MyApp # Import your custom Application class

pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
pygame.mixer.set_num_channels(16)  
my_app = MyApp() # Use your custom Application class instead of whatever is here (where the variable "my_app" gets defined)
my_app.start()
my_app.run()
sys.exit()
```

Now it should use our custom Application and load our scene on startup! Try adding a simple `Print()` statement to ```myscene.py```.

<br>

```my_scene.py```
``` py
from core.scene import Scene

class MyScene(Scene):

    def __init__(self, name):
        super().__init__(name)

    def on_load(self):
        print("Hello from My Scene!") # Normally we add our GameObjects here (more on that later), but for now, let's just print a silly statement
```


<big>You should see "Hello from My Scene!" in your terminal. We can now move onto the next step!</big>

### Encountering issues with step 1?
Issue                                                           | Potential Fix
---                                                             | ---
I get undefined class errors with the engine code!              | Check your import headers! There's lots of them so you may have missed one or two.
The print statement doesn't appear!                             | Double check your `myapp.py` and `myscene.py` files, compare them to the ones shown in the documentation. If they're the same, check that you edited `main.py`.
`SceneManager` gives an error when loading `MyScene`            | Make sure you gave the `MyScene` class a constructor! If not, make sure to give `MyScene` a name!
My classes give me a module import error!                       | If your folder structure/name is different and you copy-pasted the code, you need to edit the module imports to match your folder name.
Pygame gives me an undefined error!                             | Check that pygame is installed with `pip list`. If installed, check version pre-requisites [here!](../quickstart.md)
<br>

## Step 2 - Drawing a sprite

Now that our Scene is loaded, we can start adding `GameObjects` to the Scene!<br>
You can think of `GameObjects` as a way to represent the various objects in your game world, your UI, your player, enemies, terrain, etc

Let's start by creating a new `GameObject` in `myscene.py`

<br>

```my_scene.py```
``` py
from core.scene import Scene
from core.gameobject import GameObject # Import the GameObject class!!

class MyScene(Scene):

    ... # Constructor

    def on_load(self):
        my_go = GameObject("My GameObject") # Create a new GameObject (optionally, give it a name, not needed but can help with debugging :))
```

By their own, GameObjects do literally nothing besides sit in memory and eat your RAM away. That's where `Components` come in!

Think of `Components` as custom behaviours or instructions for our GameObject, and each GameObject can have as many components as it wants.

Let's make `my_go` draw to the screen with a `SpriteRenderer` component!

<br>

```my_scene.py```
``` py
from core.scene import Scene
from core.gameobject import GameObject
from core.components.spriterenderer import SpriteRenderer # Import the sprite renderer class

class MyScene(Scene):

    ... # Constructor

    def on_load(self):
        my_go = GameObject("My GameObject")
        my_sprite_renderer = SpriteRenderer("otter.png") # Create a new sprite renderer, it takes in a filepath (relative to the "Assets" directory) to the image it has to load
        my_go.add_component(my_sprite_renderer) # Add our component to the GameObject
        my_go.transform.scale = Vec2(100, 100) # Upscale our GameObject so the sprite renderer is visible
```

<br>

<big>With that, an otter appears!</big>


![spriteworking](../assets/spriteworking.png)

### Encountering issues with step 2?
Issue                                                           | Potential Fix
---                                                             | ---
The sprite seems stretched or warped!                           | Scaling currently uses absolute pixel values *(will fix one day)*. For now, set the scale in accordance to your sprite's aspect ratio.
I can't see the sprite at all! It's just a black screen!!       | Check the position of your gameobject, in your scene, try `print(self.camera.game_object.transform.position)` to see the center of the camera. Then you can add in the following: `my_go.transform.position = self.camera.game_object.transform.position`. This sets the GameObject's position to the camera's center position.
It still doesn't appear!                                        | Try scaling your GameObject even larger! Or maybe you forgot the `transform.scale` step?
Still a black screen...                                         | Try adding a `print()` statement to the scene `on_load()` function. If it doesn't run in your terminal, back to step 1 you go!
<br>


## Step 3 - Moving our sprite (part 1/2)

Our sprite exists but doesn't respond to user input! How do we resolve this? By writing our own `Component` class!

To begin, let's create `charactermovement.py`!

<br>

```charactermovement.py```
``` py
from core.component import Component # Import your component module

class CharacterMovement(Component):

    def __init__(self, speed, enabled=True):
        super().__init__(enabled) # Our base component class by default takes in a boolean for whether it should start as Enabled or Disabled
        self.speed = speed # Define character movement speed
```

By itself, our ```CharacterMovement``` component does nothing. ![suiseisad](../assets/suisei-sad.gif) This is where we learn of...

<big><b>Component lifecycles!</b></big>

In each component, we can derive the following functions that run (in order)

Function                                                        | When does it run?
---                                                             | ---
```awake(self)```                                               | Runs the moment the `Component` is added to it's GameObject.
```start(self, params=None)```                                  | Runs once at the start of every frame, or when the `Component` is enabled (if disabled initially).
```update(self, params=None)```                                 | Runs once per frame. Similar to a While loop.
```physics_update(self, params=None)```                         | Runs at a fixed interval instead of once per frame. Ensures physics are consistent.
```late_update(self, params=None)```                            | Runs once per frame, like `update()`, but it runs after every component `update()` has ran.
```on_render_start(self, params=None)```                        | Runs when the GameObject sends data to the screen to be rendered
```on_render_end(self, params=None)```                          | Runs after every GameObject is rendered and the full frame is drawn

Using this, let's do a simple test. Add a print statement into the `Update()` function of our component.

<br>

```charactermovement.py```
``` py
from core.component import Component

class CharacterMovement(Component):

    def __init__(self, speed, enabled=True):
        super().__init__(enabled)
        self.speed = speed

    def update(self, params=None): # params is an ambiguious way to pass in variables to the function, in this scenario tho, it's a random unused variable
        print("I am updating!!!")
```

Try adding this new component to our GameObject from **step 2**!

<br>

```my_scene.py```
``` py
from core.scene import Scene
from core.gameobject import GameObject
from core.components.spriterenderer import SpriteRenderer

from tutorial.charactermovement import CharacterMovement # Import your character movement script

class MyScene(Scene):

    ... # Constructor

    def on_load(self):
        my_go = GameObject("My GameObject")
        my_sprite_renderer = SpriteRenderer("otter.png")
        my_go.add_component(my_sprite_renderer)
        my_go.transform.scale = Vec2(100, 100)

        my_go.add_component(CharacterMovement(20)) # Create a character movement component with a move speed of 20, then add it to our GameObject
```

We'll see something like this...

```
I am updating!!!
I am updating!!!
I am updating!!!
I am updating!!!
I am updating!!!
I am updating!!!
I am updating!!!
I am updating!!!
I am updating!!!
I am updating!!!
I am updating!!!
...
```

### Encountering issues with step 3?
Issue                                                           | Potential Fix
---                                                             | ---
The `update()` function threw me an error!                      | Check your parameters in the `update()` function, see if you have `self` and `params` in your update function.
I don't understand the component lifecycle!                     | Don't worry you're not alone, it's a tad difficult to understand initially. There's a more in-depth guide to components and how they operate here!
I don't understand the use of `params`                          | 99% of the time, it's not used, but has to be included as a function parameter. It's for the `AppEvent` class to run as intended. For an example of how it's used, see the `on_collision()` function for the `Component` class.
<br>


## Step 4 - Moving our sprite (part 2/2)

We learned about updates and lifecycles in part 1, so let's put that to use now!

The idea of what we want to implement is simple.

- Every frame, check the user input
- If user input is 'W', set the movement direction to UP (0, -1), DOWN (0, 1) for 'S', etc
- After reading the user's final input, we move the GameObject's position accordingly

To read the user input, we'll use the `InputManager` utility class!

<big>`InputManager` has 3 functions. </big>

Function                                                        | What does it do?
---                                                             | ---
```key_pressed(key)```                                          | Returns `True` or `False` if the key was first pressed down
```key_held(key)```                                             | Returns `True` or `False` if the key is being held down
```key_released(key)```                                         | Returns `True` or `False` if the key was initially held down, then released up

We can use this to make our little otter move!!
<br>

Let's read the input of W, A, S and D

<br>

```charactermovement.py```
``` py
from core.component import Component
from core.utility.inputmanager import InputManager # import the InputManager class

class CharacterMovement(Component):

    def __init__(self, speed, enabled=True):
        super().__init__(enabled)
        self.speed = speed

    def update(self, params=None):
        if InputManager.key_held('w'): # Check if the key is held every frame
            print("W held") # If held, print!
        if InputManager.key_held('s'):
            print("S held")
        if InputManager.key_held('a'):
            print("A held")
        if InputManager.key_held('d'):
            print("D held")
```

Testing this now, we should be able to press our input keys and print statements appear!

```
W held
W held
W held
S held
S held
S held
A held
A held
A held
D held
D held
...
```


Translating this to motion is simple, we just replace our print statements

<br>

```charactermovement.py```
``` py
from core.component import Component
from core.utility.inputmanager import InputManager

class CharacterMovement(Component):

    def __init__(self, speed, enabled=True):
        super().__init__(enabled)
        self.speed = speed

    def update(self, params=None):
        if InputManager.key_held('w'):
            self.game_object.transform.position.y -= self.speed # Move upwards with speed
        if InputManager.key_held('s'):
            self.game_object.transform.position.y += self.speed # Move downwards with speed
        if InputManager.key_held('a'):
            self.game_object.transform.position.x -= self.speed # Move left with speed
        if InputManager.key_held('d'):
            self.game_object.transform.position.x += self.speed # Move right with speed
```

<big>Our little otter friend should now be able to move!</big>


![otter_move](../assets/otter_move.gif)

### Encountering issues with step 4?
Issue                                                           | Potential Fix
---                                                             | ---
The GameObject doesn't even move!                               | Go back a step and check if it runs the print statements. If it doesn't, check if `CharacterMovement` is even added to your GameObject *(did you skip a step? ![biboo](../assets/biboo.jpg))*
Wtf is `self.game_object.transform.position`??                  | Let's break this function down. <br>Each component stores a reference to the GameObject it's attached to *(`self.game_object`)*. <br>Each GameObject comes default with a `Transform` component to represent it's position, rotation and scale in the world *(`game_object.transform`)*. <br>Each `Transform` component stores a position value represented by 2 floats, `x` and `y`. So we can modify these values to move our sprite *(`transform.position`)*.
<br>


## Step 5 - Game Dev intricacies (OPTIONAL BUT USEFUL!!)
Here's some additional things to note for Game Dev, because as cool as the moving otter is, it won't hold up in a Production environment :(

<big>**Delta-time**</big>
---
Delta-time (or dt for short) is defined as the real world time difference between each frame. Your framerate can actually be calculated by `1 / dt`!

*Eg: A framerate of 60FPS gives a dt of approximately 1/60 (0.0166ms)*

Why do we need this? When using raw data that affects our game in real time (eg: movement). If we calculate based on a fixed value, we move a fixed distance per frame.
<br>
Think of it this way... at 20fps with a FIXED movement speed of 10m per frame, we move 200m/s (20 x 10), but upping our FPS to 60fps sends us to 600m/s (60 x 10). 

This makes the gameplay inherently different based on your device. Not very recommended.

Instead, we scale our movement by dt, so the higher our framerate, the more our speed gets scaled down, such that it appears the same across all framerates.


![deltatime](../assets/deltatime.png)


We can implement this into our `CharacterMovement` class by using the `Time` utility class!

<br>

```charactermovement.py```
``` py
from core.component import Component
from core.utility.inputmanager import InputManager
from core.time import Time # Import time

class CharacterMovement(Component):

    def __init__(self, speed, enabled=True):
        super().__init__(enabled)
        self.speed = speed

    def update(self, params=None):
        if InputManager.key_held('w'):
            self.game_object.transform.position.y -= self.speed * Time.get_deltatime() # By scaling our speed with deltatime, our movement is no longer framerate-dependent
        if InputManager.key_held('s'):
            self.game_object.transform.position.y += self.speed * Time.get_deltatime()
        if InputManager.key_held('a'):
            self.game_object.transform.position.x -= self.speed * Time.get_deltatime()
        if InputManager.key_held('d'):
            self.game_object.transform.position.x += self.speed * Time.get_deltatime()
```

<br>


<big>**Unit Vectors**</big>
---
By thinking about our movement as a vector in 2d space, we can determine it's magnitude using the Pythagorean theorem.

With this theorem though, we come across another issue of ours. Along straight axes, our motion is kept to a magnitude of 1 *(assuming speed == 1)*, very standard.
<br>
HOWEVER, along diagonals, where the length on the x axis and y axis are both 1, using pythagorean theorem gives a magnitude of **√2** instead of 1.

This means that on diagonals, our movement is faster than straight axes, it's subtle, but makes our game feel clunky. 

Let's fix this with the `Vec2` class. First, we're going to change our `CharacterMovement` class to use a movement direction.


<br>

```charactermovement.py```
``` py
from core.component import Component
from core.utility.inputmanager import InputManager
from core.time import Time
from core.vec2 import Vec2 # import Vec2

class CharacterMovement(Component):

    def __init__(self, speed, enabled=True):
        super().__init__(enabled)
        self.speed = speed

    def update(self, params=None):

        move_dir = Vec2(0, 0) # 2D vector representing our movement direction (relative to the gameObject)

        if InputManager.key_held('w'):
            move_dir.y += 1 # Update the movement direction instead of directly updating position
        if InputManager.key_held('s'):
            move_dir.y -= 1
        if InputManager.key_held('a'):
            move_dir.x -= 1
        if InputManager.key_held('d'):
            move_dir.x += 1

        movement = move_dir * speed * Time.get_deltatime() # Our motion vector, a product of the direction, the speed, and the framerate

        self.game_object.transform.position += movement # Finally, update our position with this movement vector
```


By using `Vec2.normalize()`, we can turn our movement direction vector into a *Unit Vector*, it'll maintain only its direction, but scale its magnitude to always be 1.

![unitvector](../assets/unit_vector.jpg)


<br>

```charactermovement.py```
``` py
from core.component import Component
from core.utility.inputmanager import InputManager
from core.time import Time
from core.vec2 import Vec2 # import Vec2

class CharacterMovement(Component):

    def __init__(self, speed, enabled=True):
        super().__init__(enabled)
        self.speed = speed

    def update(self, params=None):

        move_dir = Vec2(0, 0)

        if InputManager.key_held('w'):
            move_dir.y += 1
        if InputManager.key_held('s'):
            move_dir.y -= 1
        if InputManager.key_held('a'):
            move_dir.x -= 1
        if InputManager.key_held('d'):
            move_dir.x += 1

        move_dir = move_dir.normalize() # Normalize our movement vector to get a Unit Vector, prevents diagonal scaling

        movement = move_dir * speed * Time.get_deltatime()

        self.game_object.transform.position += movement
```

<big>Our movement should feel alot smoother now, and we can use this on any device!</big>

<br>

# Congrats on completing your quickstarter! All the best with your game! ![suiseiwave](../assets/suisei-wave.gif)
