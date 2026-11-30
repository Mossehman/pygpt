from core.scene import Scene
from core.gameobject import GameObject
from core.gamerenderer import GameRenderer
from core.physicsmanager import PhysicsManager
from core.audioplayer import AudioPlayer
from core.time import Time
from components.polygoncollider import PolygonCollider
from components.circlecollider import CircleCollider
from components.collider import Collider
from components.spriterenderer import SpriteRenderer
from components.rigidbody import Rigidbody
from components.transform import Transform
from components.button import Button
from utility.assetloader import AssetLoader
from utility.vec2 import Vec2
import utility.easing as Easing 

from rainier.PBird import Purple
from rainier.Wbird import Whitebird
from rainier.RBird import Red, Bird

from aaron.pig import Pig
from aaron.pigmanager import PigManager
from aaron.slingshot import SlingshotComponent
from aaron.powerpig import PowerPig
from aaron.tileablebg import TilingManager
from aaron.gamecamera import GameCamera
from aaron.winlosemanager import WinLoseManager
from aaron.lerpcomponent import Lerp
from aaron.pausemanager import PauseManager

from final.gamescene3 import GameScene3

class GameScene2(Scene):
    def __init__(self, name):
        super().__init__(name)

    def on_load(self):

        Time.time_scale = 1.0
        GameRenderer.set_backdrop(AssetLoader.load_image("sky.png"))

        # For Level text

        screen_center = Vec2(GameRenderer.width * 0.5, GameRenderer.height * 0.5)


        level_text_ui = GameObject("Level text")
        level_text_spr = level_text_ui.add_component(SpriteRenderer("level_text.png"))
        level_text_spr.apply_camera_scaling = False
        level_text_spr.opacity = 0
        level_text_spr.layer = 100
        level_text_ui.transform.position = screen_center - Vec2(0, 50)
        level_text_target_scale = Vec2(192, 74)
        level_text_start_scale = level_text_target_scale * 5
        level_text_ui.transform.scale = level_text_target_scale


        level_number_ui = GameObject("Level text")
        level_number_spr = level_number_ui.add_component(SpriteRenderer("numbers/2.png"))
        level_number_spr.apply_camera_scaling = False
        level_number_spr.opacity = 0
        level_number_spr.layer = 100
        level_number_ui.transform.position = screen_center + Vec2(0, 50)
        level_number_target_scale = Vec2(41, 69) * 1.5
        level_number_start_scale = level_number_target_scale * 5
        level_number_ui.transform.scale = level_number_target_scale

        def change_number_scale(v):
            level_number_ui.transform.scale = v

        def change_text_scale(v):
            level_text_ui.transform.scale = v

        def change_number_opacity(f):
            level_number_spr.opacity = f

        def change_text_opacity(f):
            level_text_spr.opacity = f

            

        level_text_ui.add_component(Lerp(0, 1, 0.4, 0.2)).on_lerp(change_text_opacity).set_playing(True)
        number_lerp = level_text_ui.add_component(Lerp(0, 1, 0.4, 0.8)).on_lerp(change_number_opacity).set_playing(True)
        level_text_ui.add_component(Lerp(level_text_start_scale, level_text_target_scale, 0.4, 0.2, Easing.ease_in_circ)).on_lerp(change_text_scale).set_playing(True)
        level_number_ui.add_component(Lerp(level_number_start_scale, level_number_target_scale, 0.4, 0.8, Easing.ease_in_circ)).on_lerp(change_number_scale).set_playing(True)


        def destroy_ui(_):
            level_text_ui.destroy()
            level_number_ui.destroy()
        
        def on_level_number(_):
            level_text_ui.add_component(Lerp(1, 0, 0.4, 0.8)).on_lerp(change_text_opacity).set_playing(True)
            level_text_ui.add_component(Lerp(1, 0, 0.4, 0.8)).on_lerp(change_number_opacity).set_playing(True).on_complete(destroy_ui)


        
        number_lerp.on_complete(on_level_number)

        
        redBird = GameObject("Red bird")
        whiteBird = GameObject("White bird")
        whiteBird2 = GameObject("White bird 2")
        whiteBird3 = GameObject("White bird 3")

        redBird.add_component(CircleCollider(0.5)).collider_layer = "bird"
        whiteBird.add_component(CircleCollider(0.5)).collider_layer = "bird"
        whiteBird2.add_component(CircleCollider(0.5)).collider_layer = "bird"
        whiteBird3.add_component(CircleCollider(0.5)).collider_layer = "bird"

        redBird.add_component(SpriteRenderer("red.png"))
        whiteBird.add_component(SpriteRenderer("white.png"))
        whiteBird2.add_component(SpriteRenderer("white.png"))
        whiteBird3.add_component(SpriteRenderer("white.png"))

        redBird.transform.position = Vec2(-400, 550)
        whiteBird.transform.position = Vec2(-450, 500)
        whiteBird2.transform.position = Vec2(-500, 500)
        whiteBird3.transform.position = Vec2(-550, 500)

        redBird.transform.scale = Vec2(40, 40)
        whiteBird.transform.scale = Vec2(40, 40)
        whiteBird2.transform.scale = Vec2(40, 40)
        whiteBird3.transform.scale = Vec2(40, 40)

        red1_rb = redBird.add_component(Rigidbody(200))
        red1_rb.restitution = 0.7
        red1_rb.gravity_scale = 2
        red1_rb.kinematic = True

        white_rb = whiteBird.add_component(Rigidbody(200))
        white_rb.restitution = 0.7
        white_rb.gravity_scale = 2
        white_rb.kinematic = True
        white2_rb = whiteBird2.add_component(Rigidbody(200))
        white2_rb.restitution = 0.7
        white2_rb.gravity_scale = 2
        white2_rb.kinematic = True

        white3_rb = whiteBird3.add_component(Rigidbody(200))
        white3_rb.restitution = 0.7
        white3_rb.gravity_scale = 2
        white3_rb.kinematic = True

        red1 = redBird.add_component(Red(0, 0))
        red1.launch_audio = "audio/red_launch.wav"
        white1 = whiteBird.add_component(Whitebird(0, 0))
        white1.launch_audio = "audio/white_launch.wav"
        white2 = whiteBird2.add_component(Whitebird(0, 0))
        white2.launch_audio = "audio/white_launch.wav"
        white3 = whiteBird3.add_component(Whitebird(0, 0))
        white3.launch_audio = "audio/white_launch.wav"

        self.camera.game_object.transform.position.y = GameRenderer.height * 0.5
        cam = self.camera.game_object.add_component(GameCamera())

        floor_go = GameObject("Floor")
        floor_go.add_component(PolygonCollider(PolygonCollider.BOX()))
        floor_go.transform.position.x = 500
        floor_go.transform.position.y = 650
        floor_go.transform.scale.x = 20000
        floor_go.transform.scale.y = 100



        test_block_go = GameObject("Test Block")
        test_block_go.add_component(PolygonCollider(PolygonCollider.BOX())).collider_layer = "stone"
        test_block_go.add_component(Rigidbody(20000000)).friction = 200000
        test_block_go.add_component(SpriteRenderer("stone.png"))
        test_block_go.transform.position = Vec2(480, 500)
        test_block_go.transform.scale = Vec2(80, 300)

        pig = GameObject("Pig 1")
        pig.add_component(PolygonCollider(PolygonCollider.BOX())).collider_layer = "pig"
        pig.add_component(Rigidbody(200)).friction = 100000
        pig.add_component(SpriteRenderer("wizard_pig.png"))
        pig.transform.position = Vec2(480, 300)
        pig.transform.scale = Vec2(50, 50)
        p1 = pig.add_component(PowerPig(500))

        test_block_go = GameObject("Test Block")
        test_block_go.add_component(PolygonCollider(PolygonCollider.BOX())).collider_layer = "stone"
        test_block_go.add_component(Rigidbody(20000000)).friction = 2000000
        test_block_go.add_component(SpriteRenderer("stone.png"))
        test_block_go.transform.position = Vec2(480, 500)
        test_block_go.transform.scale = Vec2(80, 300)

        test_block_go = GameObject("Test Block")
        test_block_go.add_component(PolygonCollider(PolygonCollider.BOX()))
        test_block_go.add_component(Rigidbody(50)).friction = 2000000
        test_block_go.add_component(SpriteRenderer("block.png"))
        test_block_go.transform.position = Vec2(100, 500)
        test_block_go.transform.scale = Vec2(80, 500)


        pig = GameObject("Pig 2")
        pig.add_component(PolygonCollider(PolygonCollider.BOX())).collider_layer = "pig"
        pig.add_component(Rigidbody(200)).friction = 100000
        pig.add_component(SpriteRenderer("pig.png"))
        pig.transform.position = Vec2(900, 500)
        pig.transform.scale = Vec2(50, 50)
        p2 = pig.add_component(Pig())


        test_block_go = GameObject("Test Block")
        test_block_go.add_component(PolygonCollider(PolygonCollider.BOX()))
        test_block_go.add_component(Rigidbody(200)).friction = 2000000
        test_block_go.add_component(SpriteRenderer("block.png"))
        test_block_go.transform.position = Vec2(800, 300)
        test_block_go.transform.scale = Vec2(80, 300)

        test_block_go = GameObject("Test Block")
        test_block_go.add_component(PolygonCollider(PolygonCollider.BOX()))
        test_block_go.add_component(Rigidbody(200)).friction = 2000000
        test_block_go.add_component(SpriteRenderer("block.png"))
        test_block_go.transform.position = Vec2(1000, 500)
        test_block_go.transform.scale = Vec2(80, 300)


        

        tiling_manager = GameObject("Tiling Manager")
        tiling_manager.add_component(TilingManager(1200, "ground.png"))
        tiling_manager.transform.scale = Vec2(1200, 600)
        tiling_manager.transform.position = self.camera.game_object.transform.position + Vec2(GameRenderer.width / 2 * GameRenderer.canvas_scale, - (GameRenderer.height / 2 * GameRenderer.canvas_scale) - 150) * 0.5
                
                
        slingshot_go = GameObject("Slingshot")
        slingshot_go.add_component(SpriteRenderer("slingshot_front.png")).layer = 1 
        slingshot_go.add_component(SpriteRenderer("slingshot_back.png")).layer = -1 
        slingshot_go.transform.position.x = -400
        slingshot_go.transform.position.y = 500
        slingshot_go.transform.scale.x = 200
        slingshot_go.transform.scale.y = 200
        slingshot = slingshot_go.add_component(SlingshotComponent([red1, white1, white2, white3], 200000))
        slingshot_go.get_component(SlingshotComponent).distance = 20
        slingshot.bird_shoot_event.add_listener(cam.set_attached_bird)
        slingshot.bird_die_event.add_listener(cam.bird_die)
        slingshot.aim_event.add_listener(cam.set_aiming)


        pig_manager_go = GameObject("Pig Manager")
        pig_manager = pig_manager_go.add_component(PigManager([p1, p2]))

        # For Win UI
        win_lose = GameObject("Win Lose Manager")
        win_lose_manager = win_lose.add_component(WinLoseManager(
                                                    GameScene3("Level 2"),
                                                    GameScene2(self.get_name())))

        pause_manager = GameObject("Pause Manager").add_component(PauseManager(GameScene2(self.get_name())))
        
        disable_slingshot = lambda _ : slingshot.set_enabled(False)
        def lose_game(_):
            win_lose_manager.all_birds_dead = True

        def win_game(_):
            win_lose_manager.all_pigs_dead = True


        disable_slingshot = lambda _ : slingshot.set_enabled(False)
        win_lose_manager.on_win.add_listener(disable_slingshot)
        win_lose_manager.on_lose.add_listener(disable_slingshot)

        pig_manager.on_pigs_dead.add_listener(win_game)
        slingshot.no_birds_event.add_listener(lose_game)


        PhysicsManager.add_ignore_collision("barrier", "stone")
        PhysicsManager.add_ignore_collision("barrier", "pig")
        PhysicsManager.add_ignore_collision("barrier", "bomb")
