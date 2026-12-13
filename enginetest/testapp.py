from core.application import Application
from core.scenemanager import SceneManager
from enginetest.testscene import TestScene


class TestApplication(Application):

    def start(self):
        SceneManager.load_scene(TestScene("Test"))