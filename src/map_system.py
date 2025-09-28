# -*- coding: utf-8 -*-
"""
地圖系統
負責地圖生成、渲染和碰撞檢測

功能說明:
- 生成遊戲地圖（硬牆、軟牆、空地）
- 管理地圖瓦片的渲染
- 處理碰撞檢測和可通行性檢查
- 管理軟牆摧毀和道具生成
- 確保玩家起始區域安全
"""

import pygame  # Pygame遊戲開發庫
import random  # 隨機數生成，用於地圖生成
from constants import *  # 導入遊戲常數

class MapSystem:
    """
    地圖管理系統
    
    負責管理遊戲地圖的所有功能：
    1. 地圖生成和初始化
    2. 瓦片渲染
    3. 碰撞檢測
    4. 地圖修改（摧毀軟牆等）
    """
    
    def __init__(self):
        """
        初始化地圖系統
        
        功能:
        1. 初始化地圖數據結構
        2. 載入瓦片圖片
        """
        self.map_data = []  # 二維數組，存儲地圖瓦片數據
        self.tile_images = {}  # 字典，存儲每種瓦片類型的圖片
        self._load_tile_images()  # 載入瓦片圖片
    
    def _load_tile_images(self):
        """
        載入地圖瓦片圖片
        
        功能:
        1. 為每種瓦片類型創建對應的圖片
        2. 使用不同顏色區分不同瓦片類型
        """
        # 創建簡單的彩色瓦片 (實際開發中會載入真實圖片)
        self.tile_images = {
            TILE_EMPTY: self._create_tile_surface(LIGHT_BROWN),  # 空地 - 淺棕色
            TILE_HARD_WALL: self._create_tile_surface(DARK_GRAY),  # 硬牆 - 深灰色
            TILE_SOFT_WALL: self._create_tile_surface(DARK_GRAY),  # 軟牆 - 棕色
            TILE_BOMB: self._create_tile_surface(BLACK),  # 炸彈 - 黑色
            TILE_EXPLOSION: self._create_tile_surface(RED),  # 爆炸 - 紅色
            TILE_POWERUP: self._create_tile_surface(YELLOW)  # 道具 - 黃色
        }
    
    def _create_tile_surface(self, color):
        """
        創建瓦片表面
        
        Args:
            color: 瓦片顏色 (RGB元組)
            
        Returns:
            pygame.Surface: 瓦片表面
            
        功能:
        1. 創建指定大小的瓦片表面
        2. 填充指定顏色
        3. 添加黑色邊框
        """
        # 創建瓦片表面
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
        surface.fill(color)  # 填充顏色
        
        # 添加邊框，使瓦片邊界更清晰
        pygame.draw.rect(surface, BLACK, (0, 0, TILE_SIZE, TILE_SIZE), 1)
        return surface
    
    def generate_map(self):
        """生成地圖"""
        self.map_data = []
        
        for y in range(MAP_HEIGHT):
            row = []
            for x in range(MAP_WIDTH):
                # 邊界都是硬牆
                if x == 0 or x == MAP_WIDTH - 1 or y == 0 or y == MAP_HEIGHT - 1:
                    row.append(TILE_HARD_WALL)
                # 每隔一格放置軟牆
                elif x % 2 == 0 and y % 2 == 0:
                    row.append(TILE_HARD_WALL)
                # 隨機放置軟牆
                elif random.random() < 0.3:
                    row.append(TILE_SOFT_WALL)
                else:
                    row.append(TILE_EMPTY)
            self.map_data.append(row)
        
        # 確保玩家起始位置和周圍2格範圍內是空地
        self._clear_player_area(1, 1)  # 玩家1起始位置
        self._clear_player_area(MAP_WIDTH - 2, MAP_HEIGHT - 2)  # 玩家2起始位置
    
    def _clear_player_area(self, center_x, center_y):
        """清理玩家周圍2格範圍內的軟牆，確保有足夠的移動空間"""
        # 清理3x3區域（玩家周圍2格）
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                x, y = center_x + dx, center_y + dy
                if 0 <= x < MAP_WIDTH and 0 <= y < MAP_HEIGHT:
                    # 只清理軟牆，保留硬牆（邊界和固定結構）
                    if self.map_data[y][x] == TILE_SOFT_WALL:
                        self.map_data[y][x] = TILE_EMPTY
    
    def get_tile(self, x, y):
        """獲取指定位置的瓦片類型"""
        if 0 <= x < MAP_WIDTH and 0 <= y < MAP_HEIGHT:
            return self.map_data[y][x]
        return TILE_HARD_WALL  # 超出邊界視為硬牆
    
    def set_tile(self, x, y, tile_type):
        """設置指定位置的瓦片類型"""
        if 0 <= x < MAP_WIDTH and 0 <= y < MAP_HEIGHT:
            self.map_data[y][x] = tile_type
    
    def is_walkable(self, x, y, bomb_system=None, current_player=None):
        """檢查位置是否可通行"""
        tile_type = self.get_tile(x, y)
        
        # 基本瓦片檢查
        if tile_type not in [TILE_EMPTY, TILE_POWERUP, TILE_EXPLOSION]:
            return False
        
        # 檢查是否有炸彈
        if bomb_system:
            for bomb in bomb_system.bombs:
                if bomb.grid_x == x and bomb.grid_y == y and not bomb.exploded:
                    # 如果是當前玩家放置的炸彈且玩家還沒離開過，允許通過
                    if current_player and bomb.owner_id == current_player.player_id and not bomb.owner_left:
                        return True
                    # 其他情況都會被阻擋
                    return False
        
        return True
    
    def can_place_bomb(self, x, y):
        """檢查是否可以放置炸彈"""
        return self.is_walkable(x, y)
    
    def destroy_soft_wall(self, x, y, powerup_system=None):
        """摧毀軟牆"""
        if self.get_tile(x, y) == TILE_SOFT_WALL:
            self.set_tile(x, y, TILE_EMPTY)
            
            # 隨機掉落道具
            if powerup_system and powerup_system.should_drop_powerup():
                powerup_system.spawn_powerup(x, y)
            
            return True
        return False
    
    def destroy_hard_wall(self, x, y, powerup_system=None):
        """摧毀硬牆（需要穿透能力）"""
        if self.get_tile(x, y) == TILE_HARD_WALL:
            self.set_tile(x, y, TILE_EMPTY)
            
            # 硬牆被摧毀後有更高機率掉落道具
            if powerup_system and powerup_system.should_drop_powerup():
                powerup_system.spawn_powerup(x, y)
            
            print(f"硬牆在({x}, {y})被穿透摧毀！")
            return True
        return False
    
    def get_grid_position(self, pixel_x, pixel_y):
        """將像素座標轉換為網格座標"""
        grid_x = int(pixel_x // TILE_SIZE)
        grid_y = int(pixel_y // TILE_SIZE)
        return grid_x, grid_y
    
    def get_pixel_position(self, grid_x, grid_y):
        """將網格座標轉換為像素座標"""
        pixel_x = grid_x * TILE_SIZE
        pixel_y = grid_y * TILE_SIZE
        return pixel_x, pixel_y
    
    def render(self, screen):
        """渲染地圖"""
        for y in range(MAP_HEIGHT):
            for x in range(MAP_WIDTH):
                tile_type = self.map_data[y][x]
                if tile_type in self.tile_images:
                    pixel_x, pixel_y = self.get_pixel_position(x, y)
                    screen.blit(self.tile_images[tile_type], (pixel_x, pixel_y))
