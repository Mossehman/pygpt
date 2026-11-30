from core.component import Component
from core.eventhandler import AppEvent

class PigManager(Component):
    def __init__(self, enemies, enabled=True):
        super().__init__(enabled)
        self.enemies = enemies
        self.on_pigs_dead = AppEvent()
        self.checked_pigs = False

    def update(self, params=None):
        if self.checked_pigs == True:
            return

        has_enemy = False
        for enemy in self.enemies:
            try:
                bool(enemy)
                has_enemy = True
            except ReferenceError:
                continue

        if (has_enemy == False):
            self.on_pigs_dead.invoke()
            self.checked_pigs = True

            
        
        
        # print(self.enemies)