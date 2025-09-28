# -*- coding: utf-8 -*-
"""
道具系統
負責道具的生成、管理和效果

功能說明:
- 管理所有道具的生成和銷毀
- 處理道具掉落機率計算
- 提供道具碰撞檢測
- 支持6種不同類型的道具
- 處理道具的渲染和更新
"""

import pygame  # Pygame遊戲開發庫
import random  # 隨機數生成，用於道具掉落和類型選擇
import time    # 時間處理，用於定時生成道具
from constants import *  # 導入遊戲常數
from powerup import PowerUp  # 導入道具類

class PowerUpSystem:
    """
    道具管理系統
    
    這是遊戲中道具管理的核心類，負責：
    1. 管理所有道具的生成和銷毀
    2. 處理道具掉落機率計算
    3. 提供道具碰撞檢測
    4. 支持多種道具類型
    5. 處理道具的渲染和更新
    """
    
    def __init__(self):
        """
        初始化道具系統
        
        功能:
        1. 創建道具列表
        2. 設置道具掉落機率
        3. 初始化定時生成系統
        """
        self.powerups = []  # 存儲所有道具的列表
        self.drop_chance = 0.6  # 60% 掉落機率（已從30%提高）
        
        # 定時生成系統
        self.last_spawn_time = time.time()  # 上次生成道具的時間
        self.spawn_interval = 10.0  # 生成間隔（秒）
        self.min_spawn_count = 1  # 最少生成數量
        self.max_spawn_count = 3  # 最多生成數量
    
    def should_drop_powerup(self):
        """
        檢查是否應該掉落道具
        
        Returns:
            bool: 是否應該掉落道具
            
        功能:
        1. 使用隨機數生成器
        2. 根據掉落機率判斷是否掉落
        3. 返回掉落判斷結果
        """
        # 生成0-1之間的隨機數，與掉落機率比較
        return random.random() < self.drop_chance
    
    def spawn_powerup(self, x, y):
        """
        生成道具
        
        Args:
            x (int): 道具在地圖網格中的X座標
            y (int): 道具在地圖網格中的Y座標
            
        功能:
        1. 隨機選擇道具類型
        2. 創建道具對象
        3. 將道具添加到道具列表
        """
        # 隨機選擇道具類型
        # 所有7種道具類型都有相等的被選中機率
        powerup_type = random.choice([
            POWERUP_FIRE,    # 火焰道具 - 增加炸彈威力
            POWERUP_BOMB,    # 炸彈道具 - 增加炸彈數量
            POWERUP_SPEED,   # 速度道具 - 增加移動速度
            POWERUP_KICK,    # 踢炸彈道具 - 可以踢炸彈
            POWERUP_PIERCE,  # 穿透道具 - 炸彈可穿透軟牆
            POWERUP_REMOTE,  # 遙控道具 - 可以遙控引爆炸彈
            POWERUP_SHIELD   # 防護罩道具 - 10秒內無敵狀態
        ])
        
        # 創建道具對象
        powerup = PowerUp(x, y, powerup_type)
        self.powerups.append(powerup)  # 添加到道具列表
    
    def find_empty_tiles(self, map_system):
        """
        尋找地圖上的空瓦片
        
        Args:
            map_system: 地圖系統對象
            
        Returns:
            list: 空瓦片座標列表 [(x, y), ...]
        """
        empty_tiles = []
        for y in range(MAP_HEIGHT):
            for x in range(MAP_WIDTH):
                if map_system.get_tile(x, y) == TILE_EMPTY:
                    # 檢查該位置是否已經有道具
                    has_powerup = False
                    for powerup in self.powerups:
                        if powerup.grid_x == x and powerup.grid_y == y:
                            has_powerup = True
                            break
                    
                    if not has_powerup:
                        empty_tiles.append((x, y))
        return empty_tiles
    
    def spawn_random_powerups(self, map_system):
        """
        在空地上隨機生成1到3個道具
        
        Args:
            map_system: 地圖系統對象
            
        功能:
        1. 檢查是否到了生成時間
        2. 尋找空瓦片
        3. 隨機選擇1-3個位置生成道具
        """
        current_time = time.time()
        
        # 檢查是否到了生成時間
        if current_time - self.last_spawn_time >= self.spawn_interval:
            # 尋找空瓦片
            empty_tiles = self.find_empty_tiles(map_system)
            
            if empty_tiles:
                # 隨機選擇生成數量
                spawn_count = random.randint(self.min_spawn_count, self.max_spawn_count)
                spawn_count = min(spawn_count, len(empty_tiles))  # 不能超過可用空瓦片數量
                
                # 隨機選擇位置
                selected_tiles = random.sample(empty_tiles, spawn_count)
                
                # 在選中的位置生成道具
                for x, y in selected_tiles:
                    self.spawn_powerup(x, y)
                
                print(f"🎁 定時生成 {spawn_count} 個道具在 {selected_tiles}")
            
            # 更新生成時間
            self.last_spawn_time = current_time
    
    def check_collision(self, rect):
        """
        檢查與道具的碰撞
        
        Args:
            rect: 碰撞檢測矩形
            
        Returns:
            PowerUp or None: 碰撞到的道具對象，如果沒碰撞則返回None
            
        功能:
        1. 遍歷所有道具
        2. 檢查與指定矩形的碰撞
        3. 返回第一個碰撞到的道具
        """
        # 遍歷所有道具，檢查碰撞
        for powerup in self.powerups:
            if powerup.rect.colliderect(rect):  # 使用Pygame的碰撞檢測
                return powerup  # 返回碰撞到的道具
        return None  # 沒碰撞則返回None
    
    def remove_powerup(self, powerup):
        """
        移除道具
        
        Args:
            powerup: 要移除的道具對象
            
        功能:
        1. 檢查道具是否在列表中
        2. 從列表中移除道具
        """
        if powerup in self.powerups:  # 確保道具在列表中
            self.powerups.remove(powerup)  # 移除道具
    
    def update(self, map_system=None):
        """
        更新道具狀態
        
        Args:
            map_system: 地圖系統對象，用於定時生成道具
            
        功能:
        1. 處理定時生成道具
        2. 可以在這裡添加道具動畫效果
        3. 可以在這裡添加道具過期機制
        """
        # 處理定時生成道具
        if map_system:
            self.spawn_random_powerups(map_system)
        
        # 道具通常不需要更新，但可以在這裡添加動畫效果
        # 例如：閃爍效果、旋轉效果等
    
    def render(self, screen):
        """
        渲染所有道具
        
        Args:
            screen: Pygame顯示表面
            
        功能:
        1. 批量渲染所有道具
        2. 確保道具在正確的渲染層
        """
        # 遍歷所有道具，進行渲染
        for powerup in self.powerups:
            powerup.render(screen)
