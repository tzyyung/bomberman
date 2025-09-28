# -*- coding: utf-8 -*-
"""
炸彈類
定義炸彈的屬性和行為

功能說明:
- 管理炸彈的基本屬性（位置、威力、擁有者）
- 處理炸彈的計時和爆炸邏輯
- 提供炸彈的視覺渲染
- 支持連鎖爆炸機制
- 管理玩家離開炸彈的狀態
"""

import pygame  # Pygame遊戲開發庫
import time    # 時間處理，用於炸彈計時
from constants import *  # 導入遊戲常數

class Bomb:
    """
    炸彈類
    
    這是遊戲中炸彈的核心類，負責：
    1. 管理炸彈的基本屬性
    2. 處理炸彈的計時和爆炸邏輯
    3. 提供炸彈的視覺渲染
    4. 支持連鎖爆炸機制
    5. 管理玩家與炸彈的交互狀態
    """
    
    def __init__(self, x, y, power, owner_id):
        """
        初始化炸彈
        
        Args:
            x (int): 炸彈在地圖網格中的X座標
            y (int): 炸彈在地圖網格中的Y座標
            power (int): 炸彈威力（爆炸範圍）
            owner_id (int): 放置炸彈的玩家ID
        """
        # 基本屬性
        self.grid_x = x  # 網格X座標
        self.grid_y = y  # 網格Y座標
        self.power = power  # 炸彈威力（爆炸範圍格數）
        self.owner_id = owner_id  # 擁有者玩家ID
        
        # 時間相關屬性
        self.place_time = time.time() * 1000  # 放置時間（毫秒）
        self.exploded = False  # 是否已爆炸
        self.chain_explode = False  # 是否因連鎖反應需要爆炸
        
        # 玩家交互狀態
        self.owner_left = False  # 玩家是否已經離開過炸彈位置
        
        # 像素位置（用於渲染）
        # 將網格座標轉換為像素座標，並居中在瓦片內
        self.pixel_x = x * TILE_SIZE + TILE_SIZE // 2
        self.pixel_y = y * TILE_SIZE + TILE_SIZE // 2
        
        # 創建炸彈視覺表面
        # 炸彈比瓦片稍小，留出邊距
        self.surface = pygame.Surface((TILE_SIZE - 8, TILE_SIZE - 8))
        self.surface.fill(BLACK)  # 黑色背景
        
        # 繪製白色圓形作為炸彈圖案
        pygame.draw.circle(self.surface, WHITE, (TILE_SIZE // 2 - 4, TILE_SIZE // 2 - 4), 8)
        
        # 創建碰撞矩形，用於碰撞檢測
        self.rect = self.surface.get_rect(center=(self.pixel_x, self.pixel_y))
    
    def update(self):
        """
        更新炸彈狀態
        
        功能:
        1. 目前為空實現，讓bomb_system統一處理爆炸邏輯
        2. 避免在炸彈類中直接設置exploded狀態
        3. 保持代碼結構清晰，職責分離
        """
        # 不在這裡設置exploded，讓bomb_system統一處理
        # 這樣可以避免狀態管理的混亂
        pass
    
    def should_explode(self, current_time):
        """
        檢查是否應該爆炸
        
        Args:
            current_time (float): 當前時間（毫秒）
            
        Returns:
            bool: 是否應該爆炸
            
        功能:
        1. 檢查炸彈是否已經爆炸
        2. 檢查是否達到爆炸時間
        3. 返回爆炸判斷結果
        """
        # 檢查炸彈未爆炸且已達到爆炸時間
        return not self.exploded and (current_time - self.place_time >= BOMB_TIMER)
    
    def explode_immediately(self):
        """
        立即爆炸（用於連鎖反應）
        
        功能:
        1. 設置炸彈為已爆炸狀態
        2. 用於連鎖爆炸機制
        3. 當其他炸彈爆炸觸發此炸彈時調用
        """
        self.exploded = True
    
    def render(self, screen):
        """
        渲染炸彈
        
        Args:
            screen: Pygame顯示表面
            
        功能:
        1. 如果炸彈未爆炸，在螢幕上繪製炸彈
        2. 使用預先創建的表面進行渲染
        """
        if not self.exploded:  # 只渲染未爆炸的炸彈
            screen.blit(self.surface, self.rect)
