# -*- coding: utf-8 -*-
"""
玩家系統
負責玩家角色管理、移動控制和狀態更新

功能說明:
- 管理所有玩家角色的創建和銷毀
- 處理玩家輸入事件的統一分發
- 協調玩家與其他系統的交互
- 提供玩家查詢和管理功能
- 處理玩家狀態的批量更新
"""

import pygame  # Pygame遊戲開發庫
from constants import *  # 導入遊戲常數
from player import Player  # 導入玩家類

class PlayerSystem:
    """
    玩家管理系統
    
    這是遊戲中玩家管理的核心類，負責：
    1. 管理所有玩家角色的生命週期
    2. 統一處理玩家輸入事件
    3. 協調玩家與其他系統的交互
    4. 提供玩家查詢和管理功能
    5. 處理玩家狀態的批量更新和渲染
    """
    
    def __init__(self):
        """
        初始化玩家系統
        
        功能:
        1. 創建玩家列表
        2. 初始化玩家計數器
        """
        self.players = []  # 存儲所有玩家的列表
        self.player_count = 0  # 玩家總數計數器
    
    def add_player(self, x, y, player_id):
        """
        添加玩家
        
        Args:
            x (int): 玩家在地圖網格中的X座標
            y (int): 玩家在地圖網格中的Y座標
            player_id (int): 玩家唯一標識
            
        功能:
        1. 創建新的玩家對象
        2. 將玩家添加到玩家列表
        3. 更新玩家計數器
        """
        # 創建新的玩家對象
        player = Player(x, y, player_id)
        self.players.append(player)  # 添加到玩家列表
        self.player_count += 1  # 增加玩家計數
    
    def handle_event(self, event):
        """
        處理玩家輸入事件
        
        Args:
            event: Pygame事件對象
            
        功能:
        1. 將事件分發給所有存活的玩家
        2. 讓每個玩家處理自己的輸入
        """
        # 遍歷所有玩家，讓存活的玩家處理事件
        for player in self.players:
            if player.alive:  # 只處理存活的玩家
                player.handle_event(event)
    
    def update(self, map_system, bomb_system, powerup_system, audio_system=None):
        """
        更新所有玩家狀態
        
        Args:
            map_system: 地圖系統，用於碰撞檢測
            bomb_system: 炸彈系統，用於炸彈相關操作
            powerup_system: 道具系統，用於遙控引爆
            audio_system: 音效系統，用於播放音效
            
        功能:
        1. 批量更新所有存活的玩家
        2. 傳遞必要的系統引用
        """
        # 遍歷所有玩家，更新存活的玩家
        for player in self.players:
            if player.alive:  # 只更新存活的玩家
                player.update(map_system, bomb_system, powerup_system, audio_system)
    
    def render(self, screen):
        """
        渲染所有玩家
        
        Args:
            screen: Pygame顯示表面
            
        功能:
        1. 批量渲染所有存活的玩家
        2. 確保玩家在正確的渲染層
        """
        # 遍歷所有玩家，渲染存活的玩家
        for player in self.players:
            if player.alive:  # 只渲染存活的玩家
                player.render(screen)
    
    def get_alive_players(self):
        """
        獲取存活的玩家列表
        
        Returns:
            list: 存活的玩家列表
            
        功能:
        1. 過濾出所有存活的玩家
        2. 返回存活玩家列表
        """
        return [p for p in self.players if p.alive]
    
    def get_player_by_id(self, player_id):
        """
        根據ID獲取玩家
        
        Args:
            player_id (int): 玩家ID
            
        Returns:
            Player or None: 找到的玩家對象，如果沒找到則返回None
            
        功能:
        1. 根據玩家ID查找對應的玩家
        2. 返回找到的玩家對象
        """
        # 遍歷所有玩家，查找指定ID的玩家
        for player in self.players:
            if player.player_id == player_id:
                return player
        return None  # 沒找到則返回None
