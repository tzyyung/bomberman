# -*- coding: utf-8 -*-
"""
道具類
定義各種道具的屬性和外觀

功能說明:
- 管理道具的基本屬性（位置、類型）
- 提供道具的視覺渲染
- 支持6種不同類型的道具
- 使用字母標識代替emoji，避免字體問題
- 提供統一的道具外觀管理
"""

import pygame  # Pygame遊戲開發庫
from constants import *  # 導入遊戲常數

class PowerUp:
    """
    道具類
    
    這是遊戲中道具的核心類，負責：
    1. 管理道具的基本屬性
    2. 提供道具的視覺渲染
    3. 支持多種道具類型
    4. 處理道具的外觀設置
    """
    
    def __init__(self, x, y, powerup_type):
        """
        初始化道具
        
        Args:
            x (int): 道具在地圖網格中的X座標
            y (int): 道具在地圖網格中的Y座標
            powerup_type (int): 道具類型（POWERUP_FIRE等）
        """
        # 基本屬性
        self.grid_x = x  # 網格X座標
        self.grid_y = y  # 網格Y座標
        self.type = powerup_type  # 道具類型
        
        # 像素位置（用於渲染）
        # 將網格座標轉換為像素座標，並居中在瓦片內
        self.pixel_x = x * TILE_SIZE + TILE_SIZE // 2
        self.pixel_y = y * TILE_SIZE + TILE_SIZE // 2
        
        # 創建道具視覺表面
        # 道具比瓦片稍小，留出邊距
        self.surface = pygame.Surface((TILE_SIZE - 8, TILE_SIZE - 8))
        self.rect = self.surface.get_rect(center=(self.pixel_x, self.pixel_y))
        
        # 根據道具類型設置顏色和圖示
        self._setup_appearance()
    
    def _setup_appearance(self):
        """
        設置道具外觀
        
        功能:
        1. 根據道具類型設置背景顏色
        2. 繪製對應的字母標識
        3. 使用不同顏色區分不同道具
        """
        if self.type == POWERUP_FIRE:
            # 火焰道具：紅色背景，F字母
            self.surface.fill(RED)
            self._draw_text("F")  # Fire - 增加炸彈威力
        elif self.type == POWERUP_BOMB:
            # 炸彈道具：黑色背景，B字母
            self.surface.fill(BLACK)
            self._draw_text("B")  # Bomb - 增加炸彈數量
        elif self.type == POWERUP_SPEED:
            # 速度道具：黃色背景，S字母
            self.surface.fill(YELLOW)
            self._draw_text("S")  # Speed - 增加移動速度
        elif self.type == POWERUP_KICK:
            # 踢炸彈道具：綠色背景，K字母
            self.surface.fill(GREEN)
            self._draw_text("K")  # Kick - 可以踢炸彈
        elif self.type == POWERUP_PIERCE:
            # 穿透道具：橙色背景，P字母
            self.surface.fill(ORANGE)
            self._draw_text("P")  # Pierce - 炸彈可穿透軟牆
        elif self.type == POWERUP_REMOTE:
            # 遙控道具：藍色背景，R字母
            self.surface.fill(BLUE)
            self._draw_text("R")  # Remote - 可以遙控引爆炸彈
        elif self.type == POWERUP_SHIELD:
            # 防護罩道具：紫色背景，H字母
            self.surface.fill(PURPLE)
            self._draw_text("H")  # Shield - 10秒內無敵狀態
    
    def _draw_text(self, text):
        """
        在道具表面繪製文字
        
        Args:
            text (str): 要繪製的文字
            
        功能:
        1. 使用默認字體渲染文字
        2. 將文字居中顯示在道具表面
        3. 使用白色文字確保可讀性
        """
        # 使用簡單的默認字體，避免字體兼容性問題
        font = pygame.font.Font(None, 24)
        text_surface = font.render(text, True, WHITE)  # 白色文字
        
        # 將文字居中顯示在道具表面
        text_rect = text_surface.get_rect(center=(TILE_SIZE // 2 - 4, TILE_SIZE // 2 - 4))
        self.surface.blit(text_surface, text_rect)
    
    def render(self, screen):
        """
        渲染道具
        
        Args:
            screen: Pygame顯示表面
            
        功能:
        1. 在螢幕上繪製道具
        2. 使用預先創建的表面進行渲染
        """
        screen.blit(self.surface, self.rect)
