from pathlib import Path
import pygame

# Helper class for loading game assets
class AssetLoader:
    image_cache = {}
    audio_cache = {}

    assets_folder = "normalassets" # This is so we can change the assets at runtime ;)
    def __init__(self):
        return

    @staticmethod
    def get_asset_path(name):
        return str(Path(__file__).resolve().parent.parent / AssetLoader.assets_folder / name)
    
    @staticmethod
    def load_image(name, size=None, transparency=True):
        assets_dir = Path(__file__).resolve().parent.parent / AssetLoader.assets_folder
        path = assets_dir / name
        if (path.is_file() == False):
            raise FileNotFoundError(path) # If file doesn't even exist, throw an error (shld change this to load a placeholder asset ngl)
        
        image = None
        filepath = str(path)
        if (filepath not in AssetLoader.image_cache):
            image = pygame.image.load(filepath) # Load the image if not in cache
            image = image.convert_alpha() if transparency else image.convert()
            AssetLoader.image_cache[filepath] = image # Cache the images when needed, prevents the need for an additional file read from disk
        else:
            image = AssetLoader.image_cache[filepath] # if already in cache, just read image from there

        # Resize image as per needed
        if (size is not None):
            return pygame.transform.smoothscale(image, size)
        return image


    def load_audio(name):
        assets_dir = Path(__file__).resolve().parent.parent / AssetLoader.assets_folder
        path = assets_dir / name
        if (path.is_file() == False):
            raise FileNotFoundError(path)

        filepath = str(path)
        sound = AssetLoader.audio_cache[filepath] if filepath in AssetLoader.audio_cache else pygame.mixer.Sound(filepath)
        AssetLoader.audio_cache[filepath] = sound
        return sound
        
    @staticmethod
    def clear_cache():
        AssetLoader.image_cache.clear()
        AssetLoader.audio_cache.clear()
        