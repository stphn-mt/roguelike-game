import numpy as np
from tcod.console import Console

import tile_types

class GameMap:
    def __init__(self, width:int, height: int):
        self.width, self.height = width, height
        #create 2D array filed with tile_types.floor
        self.tiles = np.full((width, height), fill_value=tile_types.floor, order="F")
        #demonstrate creating walls
        self.tiles[30:33, 22] = tile_types.wall

    def in_bounds(self, x: int, y: int) -> bool:
        """Return true if x,y are inside of the bounds of this map"""
        return 0 <= x < self.width and 0 <= y< self.height
    #renders entire map more quickly than if using console.print
    def render(self, console: Console)->None:
        console.tiles_rgb[0:self.width, 0:self.height] = self.tiles["dark"]
