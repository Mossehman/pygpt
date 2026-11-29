from core.component import Component
from final.mainmenu import MainMenuScene
from core.scenemanager import SceneManager

class LoadMenu(Component):
    def __init__(self, enabled=True):
        super().__init__(enabled)

    def load_menu(self, params=None):
        SceneManager.load_scene(MainMenuScene("Main Menu"))