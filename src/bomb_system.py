# -*- coding: utf-8 -*-
"""
炸彈系統
負責炸彈的放置、爆炸和連鎖反應

功能說明:
- 管理所有炸彈的生命週期
- 處理炸彈的放置和移動
- 實現炸彈爆炸和連鎖反應
- 管理爆炸效果的顯示
- 處理炸彈與地圖的交互
- 提供音效支持
"""

import pygame  # Pygame遊戲開發庫
import time    # 時間處理，用於炸彈計時
from constants import *  # 導入遊戲常數
from bomb import Bomb  # 導入炸彈類

class BombSystem:
    """
    炸彈管理系統
    
    這是遊戲中炸彈管理的核心類，負責：
    1. 管理所有炸彈的創建和銷毀
    2. 處理炸彈的放置和移動
    3. 實現炸彈爆炸和連鎖反應
    4. 管理爆炸效果的顯示
    5. 處理炸彈與地圖的交互
    """
    
    def __init__(self):
        """
        初始化炸彈系統
        
        功能:
        1. 創建炸彈列表
        2. 創建爆炸效果列表
        """
        self.bombs = []  # 存儲所有炸彈的列表
        self.explosions = []  # 存儲所有爆炸效果的列表
    
    def place_bomb(self, x, y, power, owner_id, audio_system=None):
        """
        放置炸彈
        
        Args:
            x (int): 炸彈在地圖網格中的X座標
            y (int): 炸彈在地圖網格中的Y座標
            power (int): 炸彈威力（爆炸範圍）
            owner_id (int): 放置炸彈的玩家ID
            audio_system: 音效系統，用於播放音效
            
        功能:
        1. 創建新的炸彈對象
        2. 將炸彈添加到炸彈列表
        3. 播放放置炸彈音效
        """
        # 創建新的炸彈對象
        bomb = Bomb(x, y, power, owner_id)
        self.bombs.append(bomb)  # 添加到炸彈列表
        
        # 播放放置炸彈音效
        if audio_system:
            audio_system.play_bomb_place_sound()
    
    def can_place_bomb(self, x, y):
        """
        檢查是否可以放置炸彈
        
        Args:
            x (int): 目標網格X座標
            y (int): 目標網格Y座標
            
        Returns:
            bool: 是否可以放置炸彈
            
        功能:
        1. 檢查該位置是否已有炸彈
        2. 返回是否可以放置的結果
        """
        # 檢查該位置是否已有炸彈
        for bomb in self.bombs:
            if bomb.grid_x == x and bomb.grid_y == y:
                return False  # 位置已有炸彈，不能放置
        return True  # 位置空閒，可以放置
    
    def kick_bomb(self, bomb, new_x, new_y):
        """
        踢炸彈到新位置
        
        Args:
            bomb: 要移動的炸彈對象
            new_x (int): 新位置的網格X座標
            new_y (int): 新位置的網格Y座標
            
        功能:
        1. 更新炸彈的網格位置
        2. 更新炸彈的像素位置
        3. 更新碰撞矩形位置
        4. 重置離開標記
        """
        # 更新炸彈的網格位置
        bomb.grid_x = new_x
        bomb.grid_y = new_y
        
        # 更新炸彈的像素位置
        bomb.pixel_x = new_x * TILE_SIZE + TILE_SIZE // 2
        bomb.pixel_y = new_y * TILE_SIZE + TILE_SIZE // 2
        
        # 更新碰撞矩形位置
        bomb.rect.center = (bomb.pixel_x, bomb.pixel_y)
        
        # 重置離開標記，因為炸彈被踢到了新位置
        # 玩家可以重新通過這個炸彈
        bomb.owner_left = False
    
    def remote_explode_bomb(self, bomb, map_system, powerup_system, audio_system=None):
        """
        遙控引爆炸彈
        
        Args:
            bomb: 要引爆的炸彈對象
            map_system: 地圖系統
            powerup_system: 道具系統
            audio_system: 音效系統
            
        功能:
        1. 立即引爆指定的炸彈
        2. 觸發完整的爆炸效果
        3. 用於遙控炸彈功能
        """
        if not bomb.exploded:  # 確保炸彈未爆炸
            bomb.explode_immediately()  # 設置為已爆炸
            # 直接觸發爆炸效果
            self._explode_bomb(bomb, map_system, powerup_system, audio_system, None)
    
    def update(self, map_system, powerup_system, audio_system=None, player_system=None):
        """更新所有炸彈狀態"""
        current_time = time.time() * 1000  # 轉換為毫秒
        
        # 更新炸彈
        bombs_to_remove = []
        for bomb in self.bombs:
            bomb.update()
            
            # 檢查是否該爆炸（正常計時或連鎖爆炸）
            if bomb.should_explode(current_time) or bomb.chain_explode:
                self._explode_bomb(bomb, map_system, powerup_system, audio_system, player_system)
                bombs_to_remove.append(bomb)
        
        # 移除已爆炸的炸彈
        for bomb in bombs_to_remove:
            self.bombs.remove(bomb)
        
        # 更新爆炸效果
        self._update_explosions(current_time, map_system)
    
    def _explode_bomb(self, bomb, map_system, powerup_system, audio_system=None, player_system=None):
        """炸彈爆炸"""
        # 播放爆炸音效
        if audio_system:
            audio_system.play_bomb_explode_sound()
        
        # 檢查炸彈擁有者是否有穿透能力
        can_pierce = False
        if player_system:
            owner = player_system.get_player_by_id(bomb.owner_id)
            if owner and owner.can_pierce:
                can_pierce = True
        
        # 創建爆炸效果
        explosion_tiles = [(bomb.grid_x, bomb.grid_y)]  # 中心點
        
        # 向四個方向擴散
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # 上下左右
        
        for dx, dy in directions:
            for i in range(1, bomb.power + 1):
                x = bomb.grid_x + dx * i
                y = bomb.grid_y + dy * i
                
                # 檢查邊界
                if x < 0 or x >= MAP_WIDTH or y < 0 or y >= MAP_HEIGHT:
                    break
                
                tile_type = map_system.get_tile(x, y)
                
                # 如果是硬牆，停止擴散（穿透能力不能穿透硬牆）
                if tile_type == TILE_HARD_WALL:
                    break
                
                # 如果是軟牆，摧毀它
                if tile_type == TILE_SOFT_WALL:
                    map_system.destroy_soft_wall(x, y, powerup_system)
                    # 添加爆炸瓦片
                    explosion_tiles.append((x, y))
                    # 如果有穿透能力，繼續擴散；否則停止
                    if not can_pierce:
                        break
                    else:
                        continue
                
                # 添加爆炸瓦片（空地和爆炸區域）
                explosion_tiles.append((x, y))
        
        # 創建爆炸效果並設置地圖瓦片
        for x, y in explosion_tiles:
            # 設置地圖瓦片為爆炸狀態
            map_system.set_tile(x, y, TILE_EXPLOSION)
            
            explosion = {
                'x': x,
                'y': y,
                'start_time': time.time() * 1000,
                'duration': EXPLOSION_DURATION
            }
            self.explosions.append(explosion)
        
        # 檢查連鎖爆炸 - 檢查爆炸範圍內的所有炸彈
        self._check_chain_explosions(explosion_tiles)
    
    def _check_chain_explosions(self, explosion_tiles):
        """
        檢查連鎖爆炸
        
        Args:
            explosion_tiles: 爆炸範圍內的所有瓦片座標列表
            
        功能:
        1. 檢查爆炸範圍內是否有其他炸彈
        2. 如果有，立即引爆這些炸彈
        3. 觸發連鎖反應
        """
        bombs_to_explode = []
        
        # 找出爆炸範圍內的所有炸彈
        for bomb in self.bombs:
            if not bomb.exploded:  # 只處理未爆炸的炸彈
                for x, y in explosion_tiles:
                    if bomb.grid_x == x and bomb.grid_y == y:
                        bombs_to_explode.append(bomb)
                        break  # 找到一個就夠了，避免重複
        
        # 引爆找到的炸彈
        for bomb in bombs_to_explode:
            bomb.explode_immediately()
            # 標記為需要立即爆炸，在下一幀處理
            bomb.chain_explode = True
    
    def _update_explosions(self, current_time, map_system):
        """更新爆炸效果"""
        explosions_to_remove = []
        
        for explosion in self.explosions:
            if current_time - explosion['start_time'] >= explosion['duration']:
                explosions_to_remove.append(explosion)
        
        for explosion in explosions_to_remove:
            # 將爆炸位置恢復為空地
            map_system.set_tile(explosion['x'], explosion['y'], TILE_EMPTY)
            self.explosions.remove(explosion)
    
    def check_explosion_collision(self, rect):
        """檢查矩形是否與爆炸碰撞"""
        for explosion in self.explosions:
            explosion_rect = pygame.Rect(
                explosion['x'] * TILE_SIZE,
                explosion['y'] * TILE_SIZE,
                TILE_SIZE,
                TILE_SIZE
            )
            if rect.colliderect(explosion_rect):
                return True
        return False
    
    def render(self, screen):
        """渲染炸彈和爆炸效果"""
        # 渲染炸彈
        for bomb in self.bombs:
            bomb.render(screen)
        
        # 渲染爆炸效果
        for explosion in self.explosions:
            explosion_rect = pygame.Rect(
                explosion['x'] * TILE_SIZE,
                explosion['y'] * TILE_SIZE,
                TILE_SIZE,
                TILE_SIZE
            )
            pygame.draw.rect(screen, RED, explosion_rect)
            pygame.draw.rect(screen, ORANGE, explosion_rect, 2)
