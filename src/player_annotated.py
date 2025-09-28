# -*- coding: utf-8 -*-
"""
玩家類 - 詳細註解版本
定義玩家角色的屬性和行為

功能說明:
- 管理玩家位置和移動
- 處理炸彈放置和踢炸彈
- 管理玩家屬性和特殊能力
- 處理道具收集和效果
- 處理玩家輸入和狀態更新
"""

import pygame  # Pygame遊戲開發庫
from constants import *  # 導入遊戲常數

class Player:
    """
    玩家角色類
    
    這是遊戲中玩家角色的核心類，負責：
    1. 管理玩家位置和移動
    2. 處理炸彈放置和踢炸彈
    3. 管理玩家屬性和特殊能力
    4. 處理道具收集
    5. 處理用戶輸入
    """
    
    def __init__(self, x, y, player_id):
        """
        初始化玩家
        
        Args:
            x (int): 玩家在地圖網格中的X座標
            y (int): 玩家在地圖網格中的Y座標
            player_id (int): 玩家ID（1或2）
        """
        self.player_id = player_id  # 玩家唯一標識
        self.alive = True  # 玩家存活狀態
        
        # 位置相關屬性
        # 網格座標（用於地圖邏輯）
        self.grid_x = x
        self.grid_y = y
        
        # 像素位置（用於渲染）
        # 將網格座標轉換為像素座標，並居中在瓦片內
        self.pixel_x = x * TILE_SIZE + TILE_SIZE // 2
        self.pixel_y = y * TILE_SIZE + TILE_SIZE // 2
        
        # 玩家基本屬性
        self.speed = PLAYER_SPEED  # 移動速度（像素/幀）
        self.bomb_count = 1  # 當前可用的炸彈數量
        self.max_bombs = 1  # 最大炸彈數量
        self.bomb_power = 1  # 炸彈威力（爆炸範圍）
        
        # 特殊能力
        self.can_kick = False  # 是否可以踢炸彈
        self.can_pierce = False  # 炸彈是否可以穿透軟牆
        self.can_remote = False  # 是否可以遙控引爆炸彈
        
        # 移動狀態
        self.moving = False  # 是否正在移動
        self.direction = DIRECTION_DOWN  # 當前面向方向
        
        # 創建玩家視覺表面
        # 根據玩家ID選擇顏色（玩家1藍色，玩家2紅色）
        self.surface = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE))
        self.surface.fill(BLUE if player_id == 1 else RED)
        # 創建碰撞矩形，用於碰撞檢測
        self.rect = self.surface.get_rect(center=(self.pixel_x, self.pixel_y))
        
        # 輸入狀態追蹤
        # 記錄哪些按鍵當前被按下
        self.keys_pressed = {
            'up': False,     # 向上移動
            'down': False,   # 向下移動
            'left': False,   # 向左移動
            'right': False,  # 向右移動
            'bomb': False,   # 放置炸彈
            'kick': False,   # 踢炸彈
            'remote': False  # 遙控引爆炸彈
        }
    
    def handle_event(self, event):
        """
        處理輸入事件
        
        Args:
            event: Pygame事件對象
            
        功能:
        1. 處理按鍵按下事件
        2. 處理按鍵釋放事件
        """
        if event.type == pygame.KEYDOWN:  # 按鍵按下
            self._handle_keydown(event.key)
        elif event.type == pygame.KEYUP:  # 按鍵釋放
            self._handle_keyup(event.key)
    
    def _handle_keydown(self, key):
        """
        處理按鍵按下事件
        
        Args:
            key: 被按下的鍵
            
        功能:
        1. 根據玩家ID獲取對應的按鍵映射
        2. 設置對應的按鍵狀態為True
        """
        # 獲取該玩家的按鍵映射
        player_keys = KEY_MAPPING[f'player{self.player_id}']
        
        # 根據按下的鍵設置對應的狀態
        if key == player_keys['up']:
            self.keys_pressed['up'] = True
        elif key == player_keys['down']:
            self.keys_pressed['down'] = True
        elif key == player_keys['left']:
            self.keys_pressed['left'] = True
        elif key == player_keys['right']:
            self.keys_pressed['right'] = True
        elif key == player_keys['bomb']:
            self.keys_pressed['bomb'] = True
        elif key == player_keys['kick']:
            self.keys_pressed['kick'] = True
        elif key == player_keys['remote']:
            self.keys_pressed['remote'] = True
    
    def _handle_keyup(self, key):
        """
        處理按鍵釋放事件
        
        Args:
            key: 被釋放的鍵
            
        功能:
        1. 根據玩家ID獲取對應的按鍵映射
        2. 設置對應的按鍵狀態為False
        """
        # 獲取該玩家的按鍵映射
        player_keys = KEY_MAPPING[f'player{self.player_id}']
        
        # 根據釋放的鍵清除對應的狀態
        if key == player_keys['up']:
            self.keys_pressed['up'] = False
        elif key == player_keys['down']:
            self.keys_pressed['down'] = False
        elif key == player_keys['left']:
            self.keys_pressed['left'] = False
        elif key == player_keys['right']:
            self.keys_pressed['right'] = False
        elif key == player_keys['bomb']:
            self.keys_pressed['bomb'] = False
        elif key == player_keys['kick']:
            self.keys_pressed['kick'] = False
        elif key == player_keys['remote']:
            self.keys_pressed['remote'] = False
    
    def update(self, map_system, bomb_system, powerup_system, audio_system=None):
        """
        更新玩家狀態
        
        Args:
            map_system: 地圖系統，用於碰撞檢測
            bomb_system: 炸彈系統，用於炸彈相關操作
            powerup_system: 道具系統，用於遙控引爆
            audio_system: 音效系統，用於播放音效
            
        功能:
        1. 處理玩家移動
        2. 檢查炸彈離開狀態
        3. 處理炸彈放置
        4. 處理踢炸彈
        5. 處理遙控引爆炸彈
        """
        if not self.alive:  # 如果玩家已死亡，不進行更新
            return
        
        # 記錄移動前的位置，用於檢查是否離開炸彈
        old_x, old_y = self.grid_x, self.grid_y
        
        # 處理玩家移動
        self._handle_movement(map_system, bomb_system)
        
        # 檢查是否離開了炸彈位置
        # 如果位置發生變化，檢查是否離開了炸彈
        if (old_x, old_y) != (self.grid_x, self.grid_y):
            self._check_bomb_leave(bomb_system, old_x, old_y)
        
        # 處理炸彈放置
        # 如果按下炸彈鍵且有可用炸彈
        if self.keys_pressed['bomb'] and self.bomb_count > 0:
            self._place_bomb(bomb_system, map_system, audio_system)
        
        # 處理踢炸彈
        # 如果按下踢炸彈鍵且擁有踢炸彈能力
        if self.keys_pressed['kick'] and self.can_kick:
            self._kick_bomb(bomb_system, map_system)
        
        # 處理遙控引爆炸彈
        # 如果按下遙控鍵且擁有遙控能力
        if self.keys_pressed['remote'] and self.can_remote:
            self._remote_explode_bomb(bomb_system, map_system, powerup_system, audio_system)
    
    def _handle_movement(self, map_system, bomb_system):
        """
        處理玩家移動
        
        Args:
            map_system: 地圖系統，用於碰撞檢測
            bomb_system: 炸彈系統，用於檢查炸彈阻擋
            
        功能:
        1. 計算移動方向
        2. 更新玩家朝向
        3. 檢查碰撞
        4. 更新位置
        """
        # 計算移動方向向量
        dx = 0  # X方向移動量
        dy = 0  # Y方向移動量
        
        # 根據按鍵狀態計算移動方向
        if self.keys_pressed['up']:
            dy = -1  # 向上移動
            self.direction = DIRECTION_UP
        elif self.keys_pressed['down']:
            dy = 1   # 向下移動
            self.direction = DIRECTION_DOWN
        elif self.keys_pressed['left']:
            dx = -1  # 向左移動
            self.direction = DIRECTION_LEFT
        elif self.keys_pressed['right']:
            dx = 1   # 向右移動
            self.direction = DIRECTION_RIGHT
        
        # 如果有移動輸入
        if dx != 0 or dy != 0:
            self.moving = True  # 設置移動狀態
            
            # 計算新的像素位置
            new_pixel_x = self.pixel_x + dx * self.speed
            new_pixel_y = self.pixel_y + dy * self.speed
            
            # 將像素位置轉換為網格座標
            new_grid_x, new_grid_y = map_system.get_grid_position(new_pixel_x, new_pixel_y)
            
            # 檢查是否可以移動到新位置
            if self._can_move_to(new_grid_x, new_grid_y, map_system, bomb_system):
                # 更新位置
                self.pixel_x = new_pixel_x
                self.pixel_y = new_pixel_y
                self.grid_x = int(new_grid_x)
                self.grid_y = int(new_grid_y)
                
                # 更新碰撞矩形位置
                self.rect.center = (self.pixel_x, self.pixel_y)
        else:
            self.moving = False  # 沒有移動輸入，設置為靜止狀態
    
    def _can_move_to(self, grid_x, grid_y, map_system, bomb_system=None):
        """
        檢查是否可以移動到指定位置
        
        Args:
            grid_x (int): 目標網格X座標
            grid_y (int): 目標網格Y座標
            map_system: 地圖系統，用於檢查瓦片類型
            bomb_system: 炸彈系統，用於檢查炸彈阻擋
            
        Returns:
            bool: 是否可以移動到該位置
            
        功能:
        1. 檢查目標位置是否可通行
        2. 檢查是否與其他玩家碰撞
        """
        # 檢查目標位置是否可通行
        # 包括檢查瓦片類型和炸彈阻擋
        if not map_system.is_walkable(grid_x, grid_y, bomb_system, self):
            return False
        
        # 檢查是否與其他玩家碰撞
        # 注意：這裡需要從外部傳入所有玩家列表
        # 當前實現有問題，需要修正
        for other_player in [p for p in [self] if p != self]:
            if (other_player.alive and 
                other_player.grid_x == grid_x and 
                other_player.grid_y == grid_y):
                return False
        
        return True
    
    def _check_bomb_leave(self, bomb_system, old_x, old_y):
        """
        檢查是否離開了炸彈位置
        
        Args:
            bomb_system: 炸彈系統，用於查找炸彈
            old_x (int): 移動前的網格X座標
            old_y (int): 移動前的網格Y座標
            
        功能:
        1. 檢查舊位置是否有自己的炸彈
        2. 檢查新位置是否沒有炸彈
        3. 設置炸彈的離開標記
        """
        # 檢查舊位置是否有自己的炸彈
        for bomb in bomb_system.bombs:
            if (bomb.grid_x == old_x and bomb.grid_y == old_y and 
                bomb.owner_id == self.player_id and not bomb.exploded and not bomb.owner_left):
                
                # 檢查新位置是否沒有炸彈
                has_bomb_at_new_position = False
                for other_bomb in bomb_system.bombs:
                    if (other_bomb.grid_x == self.grid_x and 
                        other_bomb.grid_y == self.grid_y and 
                        not other_bomb.exploded):
                        has_bomb_at_new_position = True
                        break
                
                # 如果新位置沒有炸彈，標記玩家已離開炸彈
                if not has_bomb_at_new_position:
                    bomb.owner_left = True
                    print(f"玩家{self.player_id}離開了炸彈位置({old_x}, {old_y})")
    
    def _place_bomb(self, bomb_system, map_system, audio_system=None):
        """
        放置炸彈
        
        Args:
            bomb_system: 炸彈系統，用於放置炸彈
            map_system: 地圖系統，用於檢查位置
            audio_system: 音效系統，用於播放音效
            
        功能:
        1. 檢查地圖位置是否可放置炸彈
        2. 檢查是否沒有其他炸彈
        3. 檢查是否有可用炸彈數量
        4. 放置炸彈到當前位置
        """
        # 檢查地圖位置是否可放置炸彈且沒有其他炸彈且有可用炸彈數量
        if (map_system.can_place_bomb(self.grid_x, self.grid_y) and 
            bomb_system.can_place_bomb(self.grid_x, self.grid_y) and 
            self.bomb_count > 0):
            # 放置炸彈
            bomb_system.place_bomb(self.grid_x, self.grid_y, self.bomb_power, self.player_id, audio_system)
            # 注意：不立即減少炸彈數量，讓遊戲引擎統一管理
    
    def _kick_bomb(self, bomb_system, map_system):
        """
        踢炸彈
        
        Args:
            bomb_system: 炸彈系統，用於操作炸彈
            map_system: 地圖系統，用於檢查位置
            
        功能:
        1. 檢查玩家面前是否有炸彈
        2. 檢查炸彈是否可以踢到新位置
        3. 踢炸彈到新位置
        """
        # 檢查玩家面前是否有炸彈
        kick_direction = self._get_kick_direction()
        if kick_direction is None:  # 如果沒有有效的踢方向
            return
        
        dx, dy = kick_direction  # 獲取踢的方向向量
        target_x = self.grid_x + dx  # 計算目標位置
        target_y = self.grid_y + dy
        
        # 檢查目標位置是否在邊界內
        if not (0 <= target_x < MAP_WIDTH and 0 <= target_y < MAP_HEIGHT):
            return
        
        # 檢查目標位置是否有炸彈
        bomb_to_kick = None
        for bomb in bomb_system.bombs:
            if (bomb.grid_x == target_x and bomb.grid_y == target_y and 
                not bomb.exploded):
                bomb_to_kick = bomb
                break
        
        if bomb_to_kick is None:  # 如果沒有找到炸彈
            return
        
        # 檢查炸彈是否可以踢到新位置
        new_x = target_x + dx
        new_y = target_y + dy
        
        # 檢查新位置是否在邊界內且可以踢炸彈到那裡
        if (0 <= new_x < MAP_WIDTH and 0 <= new_y < MAP_HEIGHT and 
            self._can_kick_bomb_to(new_x, new_y, map_system, bomb_system)):
            
            # 踢炸彈到新位置
            bomb_system.kick_bomb(bomb_to_kick, new_x, new_y)
            print(f"玩家{self.player_id}踢炸彈從({target_x}, {target_y})到({new_x}, {new_y})")
    
    def _remote_explode_bomb(self, bomb_system, map_system, powerup_system, audio_system=None):
        """
        遙控引爆炸彈
        
        Args:
            bomb_system: 炸彈系統實例
            map_system: 地圖系統實例
            powerup_system: 道具系統實例
            audio_system: 音效系統實例
            
        功能:
        1. 查找該玩家的所有未爆炸炸彈
        2. 引爆最舊的炸彈（最先放置的）
        3. 用於遙控炸彈功能
        """
        # 查找該玩家的所有未爆炸炸彈
        player_bombs = []
        for bomb in bomb_system.bombs:
            if bomb.owner_id == self.player_id and not bomb.exploded:
                player_bombs.append(bomb)
        
        if player_bombs:
            # 引爆最舊的炸彈（最先放置的）
            oldest_bomb = min(player_bombs, key=lambda b: b.place_time)
            bomb_system.remote_explode_bomb(oldest_bomb, map_system, powerup_system, audio_system)
            print(f"玩家{self.player_id}遙控引爆炸彈在({oldest_bomb.grid_x}, {oldest_bomb.grid_y})")
    
    def _get_kick_direction(self):
        """
        獲取踢炸彈的方向
        
        Returns:
            tuple: (dx, dy) 方向向量，如果無效則返回None
            
        功能:
        1. 根據玩家當前朝向返回對應的方向向量
        """
        if self.direction == DIRECTION_UP:
            return (0, -1)  # 向上
        elif self.direction == DIRECTION_DOWN:
            return (0, 1)   # 向下
        elif self.direction == DIRECTION_LEFT:
            return (-1, 0)  # 向左
        elif self.direction == DIRECTION_RIGHT:
            return (1, 0)   # 向右
        return None  # 無效方向
    
    def _can_kick_bomb_to(self, x, y, map_system, bomb_system):
        """
        檢查是否可以踢炸彈到指定位置
        
        Args:
            x (int): 目標網格X座標
            y (int): 目標網格Y座標
            map_system: 地圖系統，用於檢查瓦片類型
            bomb_system: 炸彈系統，用於檢查是否有其他炸彈
            
        Returns:
            bool: 是否可以踢炸彈到該位置
            
        功能:
        1. 檢查目標位置的瓦片類型
        2. 檢查該位置是否已經有炸彈
        """
        # 檢查基本瓦片類型
        tile_type = map_system.get_tile(x, y)
        
        # 只有空地、道具和爆炸區域可以踢炸彈
        if tile_type not in [TILE_EMPTY, TILE_POWERUP, TILE_EXPLOSION]:
            return False
        
        # 檢查該位置是否已經有炸彈
        for bomb in bomb_system.bombs:
            if bomb.grid_x == x and bomb.grid_y == y and not bomb.exploded:
                return False
        
        return True
    
    def collect_powerup(self, powerup):
        """
        收集道具
        
        Args:
            powerup: 道具對象
            
        功能:
        1. 根據道具類型應用相應效果
        2. 更新玩家屬性
        """
        if powerup.type == POWERUP_FIRE:
            # 火焰道具：增加炸彈威力
            self.bomb_power = min(self.bomb_power + 1, 5)
        elif powerup.type == POWERUP_BOMB:
            # 炸彈道具：增加最大炸彈數量
            self.max_bombs = min(self.max_bombs + 1, 5)
            self.bomb_count = self.max_bombs  # 同時恢復炸彈數量
        elif powerup.type == POWERUP_SPEED:
            # 速度道具：增加移動速度
            self.speed = min(self.speed + 0.2, 3.0)
        elif powerup.type == POWERUP_KICK:
            # 踢炸彈道具：獲得踢炸彈能力
            self.can_kick = True
        elif powerup.type == POWERUP_PIERCE:
            # 穿透道具：獲得穿透能力
            self.can_pierce = True
        elif powerup.type == POWERUP_REMOTE:
            # 遙控道具：獲得遙控能力
            self.can_remote = True
    
    def die(self):
        """
        玩家死亡
        
        功能:
        1. 設置玩家為死亡狀態
        2. 停止所有活動
        """
        self.alive = False
    
    def render(self, screen):
        """
        渲染玩家
        
        Args:
            screen: Pygame顯示表面
            
        功能:
        1. 如果玩家存活，在螢幕上繪製玩家
        """
        if self.alive:  # 只渲染存活的玩家
            screen.blit(self.surface, self.rect)
