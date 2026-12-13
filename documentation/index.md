# Engine documentation
Welcome! If you're reading this, you're either fixing a bug (good luck ![lmaocat](assets/lmao-cat.jpg)), are trying to understand the engine's design, or ur generally interested :D

Here, you'll find detailed breakdowns of the various components, diagrams on the engine's design, caveats to note, and generally anything that's involved with the engine.
Hope this helps!

<br>

# Naming conventions
The code uses my own naming convention, feel free to use your own / whatever your team wishes to use, this is moreso for you, the reader, to not get confused
Data-type           | Naming convention                 | Example
---                 | ---                               | ---
.py file            | snake case (no symbols)           | ```myfile.py```
class               | camel case                        | ```class MyClass```
variable            | snake case                        | ```my_var = 0```
function            | snake case                        | ```my_func()```

<br>

# Guides

## Engine
Basic stuff to get you started with creating your game!

Guide                                                           | Description
---                                                             | ---
[Player Controller Quickstart](tutorials/quickstart.md)         | Step-by-step guide to making a simple movable player controller
[Game Engine Architecture](tutorials/architecture.md)           | Detailed breakthrough of the engine's systems and how they interact
[What are Vectors?](tutorials/vectors.md)                       | Quick guide to Vector math (in 2 dimensions)

## Building
Compiling your finalised game into an executable build for all to play!

Guide                                                           | Description
---                                                             | ---
[Pygame packaging](tutorials/packaging.md)                      | Documentation on compiling your .py file into an executable file


<br>

# Code contents
Detailed breakdown of each core code in the system, split into user-facing/derived (stuff you will use) and backend (stuff that runs internally)
Classification          | Description
---                     | ---
```Base Class```        | User directly utilises this class in their game scenes/components without edits
```Derived Class```     | Same as a ```Base Class``` but inherits from an existing class
```Abstract Class```    | User inherits code from this class and never uses the base class
```Manager Class```     | Runs the core systems for the framework to be usable, usually a static class
```Utility Class```     | Wrapper functions or QOL classes to make life easier, usually a static class

## Engine
<details>
<summary>The core functional components of the engine</summary>

File                                                | Usability             | Description
---                                                 | ---                   | ---
[```gameobject.py```](code/gameobject.md)           | ```Base Class```      | Essentially containers for our components. They represent an object within the game scene itself.
[```transform.py```](code/transform.md)             | ```Derived Class``` [```(component.py)```](code/component.md)           | A bundle for our ```GameObject```'s position (```Vec2```), rotation (```float```) and scale (```Vec2```), derived from ```Component``` class
[```component.py```](code/component.md)             | ```Abstract Class```  | Abstract classes that attach to each ```GameObject``` and allows for modular behaviours
[```application.py```](code/application.md)         | ```Abstract Class```  | A base application class that allows us to define custom startup behaviour (in derived ```Application``` classes). This allows us to avoid editing ```main.py``` too heavily.
[```scene.py```](code/scene.md)                     | ```Abstract Class```  | The game scene itself that acts as a collection of ```GameObject```s that interact together. You can think of it as a way to group our ```GameObject```s together to load/unload them in 1 go.
[```scenemanager.py```](code/scenemanager.md)       | ```Manager Class```   | Handles our scene execution order and which ```Scene```(s) currently run(s), allows us to load/unload ```Scene```s easily.
[```time.py```](code/time.md)                       | ```Utility Class```   | Handles our timestep per frame update, allows us to get time related utility, such as ```deltatime```
[```eventhandler.py```](code/eventhandler.md)       | ```Base Class```      | A simple event class that functions can hook and listen to

</details>

## Graphics
<details>
<summary>How our pretty images get drawn to the screen</summary>

File                                                | Usability             | Description
---                                                 | ---                   | ---
[```spriterenderer.py```](code/spriterenderer.md)   | ```Derived Class``` [```(component.py)```](code/component.md)                 | A basic ```Component``` that takes in a file name (relative to the assets folder) and draws the image to the screen
[```animatedspriterenderer.py```](code/animatedsprite.md) | ```Derived Class``` [```(spriterenderer.py)```](code/spriterenderer.md) | Derived from the basic ```SpriteRenderer```, this takes in multiple lists of images, each with a name as the key
[```camera.py```](code/camera.md)                   | ```Derived Class``` [```(component.py)```](code/component.md)                 | Handles our game rendering scale (FOV) and rendering position in world-space. Comes pre-created in every ```Scene```
[```gamerenderer.py```](code/gamerenderer.md)       | ```Manager Class```                                                           | Handles our full game window rendering, including window sizing, canvas resolution, and most importantly, drawing our ```SpriteRenderer```s to the screen
</details>

## Math
<details>
<summary>"I don't need math, I just wanna make games!"</summary>

...

Oh buddy

Oh pal

File                                                | Usability             | Description
---                                                 | ---                   | ---
[```vec2.py```](code/vec2.md)                       | ```Base Class```           | A math utility class for storing positional values in 2 dimensions
[```easing.py```](code/easing.md)                   | ```Utility Class```           | A utility class for defining various shaped-graphs for linear interpolation, makes fixed movement feel nicer
</details>

## Physics
<details>
<summary>How things go bonk and boing</summary>

File                                                | Usability             | Description
---                                                 | ---                   | ---
[```collider.py```](code/collider.md)               | ```Derived Class``` [```(component.py)```](code/component.md)          | The base ```Component``` for detecting collisions between 2 GameObjects. Derived classes define their collision shape. Uses GJK algorithm
[```polygoncollider.py```](code/polygoncollider.md) | ```Derived Class``` [```(collider.py)```](code/collider.md)            | Derived from the basic ```Collider```, this takes in a set of points in local space and creates a **convex** polygon collider mesh
[```circlecollider.py```](code/circlecollider.md)   | ```Derived Class``` [```(collider.py)```](code/collider.md)            | Derived from the basic ```Collider```, this takes in a radius in local space and creates a circular/elliptical collider mesh
[```rigidbody.py```](code/rigidbody.md)             | ```Derived Class``` [```(component.py)```](code/component.md)          | Defines physics behaviour for the attached ```GameObject```.
[```physicsmanager.py```](code/physicsmanager.md)   | ```Manager Class```   | Handles our collision checks, collision resolutions, and collision contacts
[```contact.py```](code/contact.md)                 | ```Base Class```      | Checks how to resolve collisions between a 2 colliders
</details>

## User Input
<details>
<summary>Would it really be a game without this?</summary>

File                                                | Usability             | Description
---                                                 | ---                   | ---
[```inputmanager.py```](code/inputmanager.md)       | ```Utility Class```           | A static utility class for reading the user's keyboard inputs and their key states
[```mousemanager.py```](code/mousemanager.md)       | ```Utility Class```           | A static utility class for reading the user's mouse inputs, positions and the mouse button states
</details>


## GUI
<details>
<summary>Oooo cool screen!</summary>

File                                                | Usability             | Description
---                                                 | ---                   | ---
[```button.py```](code/button.md)                   | ```Derived Class``` [```(component.py)```](code/component.md)           | Derived from the ```Component``` class, detects when it's ```SpriteRenderer``` is hovered and clicked
</details>


## Misc
<details>
<summary>Additional stuff that doesn't belong in another sub-category</summary>

File                                                | Usability             | Description
---                                                 | ---                   | ---
[```audioplayer.py```](code/audioplayer.md)         | ```Utility Class```           | A utility class that allows for audio and bgm to be loaded and played via ```pygame```'s audio mixer
[```assetloader.py```](code/assetloader.md)         | ```Utility Class```           | A utility class for loading and caching audio and image files.
[```singleton.py```](code/singleton.md)               | ```Utility Class```               | Initially a way to create static classes, before I found out static classes existed. Only allows one object instance to exist across the lifecycle.
```scenecontext.py```                               | ```Utility Class```               | A nonsense solution for circular dependency, in the form of global variables (kill me now)
```gamerunning.py```                                | ```Utility Class```               | **ANOTHER** nonsense solution for circular dependency, it's so we can stop the game when we set the boolean to false
</details>