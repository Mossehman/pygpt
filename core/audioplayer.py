import pygame
from core.eventhandler import AppEvent
from core.utility.assetloader import AssetLoader

class AudioPlayer:
    sfx_volume = 0.4
    music_volume = 0.2

    @staticmethod
    def play_sound(filepath, volume=1.0):
        sound = AssetLoader.load_audio(filepath)
        sound.set_volume(volume * AudioPlayer.sfx_volume)
        sound.play()

    @staticmethod
    def play_bgm(filepath, loop=True, fade=500):
        bgm_path = AssetLoader.get_asset_path(filepath)
        pygame.mixer.music.load(bgm_path)
        pygame.mixer.music.set_volume(AudioPlayer.music_volume)
        pygame.mixer.music.play(-1 if loop else 0, fade_ms=fade)

    @staticmethod
    def set_music_volume(volume):
        AudioPlayer.music_volume = volume
        pygame.mixer.music.set_volume(volume)