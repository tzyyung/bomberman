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
        """
        self.powerups = []  # 存儲所有道具的列表
        self.drop_chance = 0.6  # 60% 掉落機率（已從30%提高）
    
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
        # 所有6種道具類型都有相等的被選中機率
        powerup_type = random.choice([
            POWERUP_FIRE,    # 火焰道具 - 增加炸彈威力
            POWERUP_BOMB,    # 炸彈道具 - 增加炸彈數量
            POWERUP_SPEED,   # 速度道具 - 增加移動速度
            POWERUP_KICK,    # 踢炸彈道具 - 可以踢炸彈
            POWERUP_PIERCE,  # 穿透道具 - 炸彈可穿透軟牆
            POWERUP_REMOTE   # 遙控道具 - 可以遙控引爆炸彈
        ])
        
        # 創建道具對象
        powerup = PowerUp(x, y, powerup_type)
        self.powerups.append(powerup)  # 添加到道具列表
    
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
    
    def update(self):
        """
        更新道具狀態
        
        功能:
        1. 目前為空實現
        2. 可以在這裡添加道具動畫效果
        3. 可以在這裡添加道具過期機制
        """
        # 道具通常不需要更新，但可以在這裡添加動畫效果
        # 例如：閃爍效果、旋轉效果等
        pass
    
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
