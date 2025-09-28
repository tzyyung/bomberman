# -*- coding: utf-8 -*-
"""
玩家類
定義玩家角色的屬性和行為

功能說明:
- 管理玩家位置和移動
- 處理炸彈放置和踢炸彈
- 管理玩家屬性和特殊能力
- 處理道具收集和效果
- 處理玩家輸入和狀態更新
"""

import pygame  # Pygame遊戲開發庫
import time    # 時間處理，用於防護罩計時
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
        self.kick_distance = 0  # 踢炸彈距離（格數）
        self.can_pierce = False  # 炸彈是否可以穿透軟牆
        self.can_remote = False  # 是否可以遙控引爆炸彈
        
        # 防護罩狀態
        self.has_shield = False  # 是否有防護罩
        self.shield_start_time = 0  # 防護罩開始時間
        self.shield_duration = 10000  # 防護罩持續時間（毫秒）
        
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
        """更新玩家狀態"""
        if not self.alive:
            return
        
        # 更新防護罩狀態
        self.update_shield()
        
        # 記錄移動前的位置
        old_x, old_y = self.grid_x, self.grid_y
        
        # 處理移動
        self._handle_movement(map_system, bomb_system)
        
        # 檢查是否離開了炸彈位置
        if (old_x, old_y) != (self.grid_x, self.grid_y):
            self._check_bomb_leave(bomb_system, old_x, old_y)
        
        # 處理炸彈放置
        if self.keys_pressed['bomb'] and self.bomb_count > 0:
            self._place_bomb(bomb_system, map_system, audio_system)
        
        # 處理踢炸彈
        if self.keys_pressed['kick'] and self.kick_distance > 0:
            self._kick_bomb(bomb_system, map_system)
        
        # 處理遙控引爆炸彈
        if self.keys_pressed['remote'] and self.can_remote:
            self._remote_explode_bomb(bomb_system, map_system, powerup_system, audio_system)
    
    def _handle_movement(self, map_system, bomb_system):
        """處理玩家移動"""
        # 計算移動方向
        dx = 0
        dy = 0
        
        if self.keys_pressed['up']:
            dy = -1
            self.direction = DIRECTION_UP
        elif self.keys_pressed['down']:
            dy = 1
            self.direction = DIRECTION_DOWN
        elif self.keys_pressed['left']:
            dx = -1
            self.direction = DIRECTION_LEFT
        elif self.keys_pressed['right']:
            dx = 1
            self.direction = DIRECTION_RIGHT
        
        # 如果有移動輸入
        if dx != 0 or dy != 0:
            self.moving = True
            
            # 計算新位置
            new_pixel_x = self.pixel_x + dx * self.speed
            new_pixel_y = self.pixel_y + dy * self.speed
            
            # 轉換為網格座標
            new_grid_x, new_grid_y = map_system.get_grid_position(new_pixel_x, new_pixel_y)
            
            # 檢查碰撞
            if self._can_move_to(new_grid_x, new_grid_y, map_system, bomb_system):
                self.pixel_x = new_pixel_x
                self.pixel_y = new_pixel_y
                self.grid_x = int(new_grid_x)
                self.grid_y = int(new_grid_y)
                
                # 更新矩形位置
                self.rect.center = (self.pixel_x, self.pixel_y)
        else:
            self.moving = False
    
    def _can_move_to(self, grid_x, grid_y, map_system, bomb_system=None):
        """檢查是否可以移動到指定位置"""
        # 檢查目標位置是否可通行
        if not map_system.is_walkable(grid_x, grid_y, bomb_system, self):
            return False
        
        # 檢查是否與其他玩家碰撞
        for other_player in [p for p in [self] if p != self]:  # 這裡需要從外部傳入所有玩家
            if other_player.alive and other_player.grid_x == grid_x and other_player.grid_y == grid_y:
                return False
        
        return True
    
    def _check_bomb_leave(self, bomb_system, old_x, old_y):
        """檢查是否離開了炸彈位置"""
        # 檢查舊位置是否有自己的炸彈
        for bomb in bomb_system.bombs:
            if (bomb.grid_x == old_x and bomb.grid_y == old_y and 
                bomb.owner_id == self.player_id and not bomb.exploded and not bomb.owner_left):
                # 檢查新位置是否沒有炸彈
                has_bomb_at_new_position = False
                for other_bomb in bomb_system.bombs:
                    if (other_bomb.grid_x == self.grid_x and other_bomb.grid_y == self.grid_y and 
                        not other_bomb.exploded):
                        has_bomb_at_new_position = True
                        break
                
                if not has_bomb_at_new_position:
                    bomb.owner_left = True
                    print(f"玩家{self.player_id}離開了炸彈位置({old_x}, {old_y})")
    
    def _place_bomb(self, bomb_system, map_system, audio_system=None):
        """放置炸彈"""
        # 檢查地圖位置是否可放置炸彈且沒有其他炸彈且有可用炸彈數量
        if (map_system.can_place_bomb(self.grid_x, self.grid_y) and 
            bomb_system.can_place_bomb(self.grid_x, self.grid_y) and 
            self.bomb_count > 0):
            bomb_system.place_bomb(self.grid_x, self.grid_y, self.bomb_power, self.player_id, audio_system)
            # 不立即減少炸彈數量，讓遊戲引擎統一管理
    
    def _kick_bomb(self, bomb_system, map_system):
        """踢炸彈"""
        # 檢查玩家是否有踢炸彈能力
        if self.kick_distance <= 0:
            return
        
        # 檢查玩家面前是否有炸彈
        kick_direction = self._get_kick_direction()
        if kick_direction is None:
            return
        
        dx, dy = kick_direction
        target_x = self.grid_x + dx
        target_y = self.grid_y + dy
        
        # 檢查目標位置是否在邊界內
        if not (0 <= target_x < MAP_WIDTH and 0 <= target_y < MAP_HEIGHT):
            return
        
        # 檢查目標位置是否有炸彈
        bomb_to_kick = None
        for bomb in bomb_system.bombs:
            if bomb.grid_x == target_x and bomb.grid_y == target_y and not bomb.exploded:
                bomb_to_kick = bomb
                break
        
        if bomb_to_kick is None:
            return
        
        # 計算踢炸彈的最終位置
        final_x, final_y = self._calculate_kick_destination(target_x, target_y, dx, dy, map_system, bomb_system)
        
        if final_x != target_x or final_y != target_y:
            # 踢炸彈到最終位置
            bomb_system.kick_bomb(bomb_to_kick, final_x, final_y)
            print(f"玩家{self.player_id}踢炸彈從({target_x}, {target_y})到({final_x}, {final_y})，距離{abs(final_x - target_x) + abs(final_y - target_y)}格")
    
    def _calculate_kick_destination(self, start_x, start_y, dx, dy, map_system, bomb_system):
        """
        計算踢炸彈的最終目的地
        
        Args:
            start_x, start_y: 炸彈起始位置
            dx, dy: 踢的方向
            map_system: 地圖系統
            bomb_system: 炸彈系統
            
        Returns:
            tuple: (final_x, final_y) 最終位置
        """
        current_x, current_y = start_x, start_y
        max_distance = self.kick_distance
        
        # 沿著踢的方向移動，直到遇到障礙物或達到最大距離
        for distance in range(1, max_distance + 1):
            next_x = start_x + dx * distance
            next_y = start_y + dy * distance
            
            # 檢查是否在邊界內
            if not (0 <= next_x < MAP_WIDTH and 0 <= next_y < MAP_HEIGHT):
                break
            
            # 檢查是否可以踢到這個位置
            if not self._can_kick_bomb_to(next_x, next_y, map_system, bomb_system):
                break
            
            current_x, current_y = next_x, next_y
        
        return current_x, current_y
    
    def _remote_explode_bomb(self, bomb_system, map_system, powerup_system, audio_system=None):
        """遙控引爆炸彈"""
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
        """獲取踢炸彈的方向"""
        if self.direction == DIRECTION_UP:
            return (0, -1)
        elif self.direction == DIRECTION_DOWN:
            return (0, 1)
        elif self.direction == DIRECTION_LEFT:
            return (-1, 0)
        elif self.direction == DIRECTION_RIGHT:
            return (1, 0)
        return None
    
    def _can_kick_bomb_to(self, x, y, map_system, bomb_system):
        """檢查是否可以踢炸彈到指定位置"""
        # 檢查基本瓦片類型
        tile_type = map_system.get_tile(x, y)
        
        if tile_type not in [TILE_EMPTY, TILE_POWERUP, TILE_EXPLOSION]:
            return False
        
        # 檢查該位置是否已經有炸彈
        for bomb in bomb_system.bombs:
            if bomb.grid_x == x and bomb.grid_y == y and not bomb.exploded:
                return False
        
        return True
    
    def collect_powerup(self, powerup):
        """收集道具"""
        if powerup.type == POWERUP_FIRE:
            self.bomb_power = min(self.bomb_power + 1, 5)
        elif powerup.type == POWERUP_BOMB:
            self.max_bombs = min(self.max_bombs + 1, 5)
            self.bomb_count = self.max_bombs
        elif powerup.type == POWERUP_SPEED:
            self.speed = min(self.speed + 0.2, 3.0)
        elif powerup.type == POWERUP_KICK:
            self.kick_distance = min(self.kick_distance + 1, 5)  # 最多累積5格距離
        elif powerup.type == POWERUP_PIERCE:
            self.can_pierce = True
        elif powerup.type == POWERUP_REMOTE:
            self.can_remote = True
        elif powerup.type == POWERUP_SHIELD:
            self.activate_shield()
    
    def activate_shield(self):
        """激活防護罩"""
        self.has_shield = True
        self.shield_start_time = time.time() * 1000  # 記錄開始時間（毫秒）
        print(f"🛡️ 玩家{self.player_id}獲得防護罩保護！")
    
    def update_shield(self):
        """更新防護罩狀態"""
        if self.has_shield:
            current_time = time.time() * 1000
            if current_time - self.shield_start_time >= self.shield_duration:
                self.has_shield = False
                print(f"🛡️ 玩家{self.player_id}防護罩失效！")
    
    def is_invulnerable(self):
        """檢查是否處於無敵狀態"""
        return self.has_shield
    
    def die(self):
        """玩家死亡"""
        # 如果有防護罩，則不會死亡
        if self.has_shield:
            print(f"🛡️ 玩家{self.player_id}受到防護罩保護，免疫傷害！")
            return False
        
        self.alive = False
        return True
    
    def render(self, screen):
        """渲染玩家"""
        if self.alive:
            # 如果有防護罩，先繪製防護罩圓形
            if self.has_shield:
                self._render_shield(screen)
            
            # 繪製玩家
            screen.blit(self.surface, self.rect)
    
    def _render_shield(self, screen):
        """
        渲染防護罩效果
        
        Args:
            screen: Pygame螢幕表面
            
        功能:
        1. 在玩家外圍繪製半透明圓形
        2. 使用紫色邊框表示防護罩
        3. 添加閃爍效果增強視覺效果
        """
        # 計算防護罩圓形的中心位置
        center_x = self.pixel_x
        center_y = self.pixel_y
        
        # 防護罩圓形半徑（比玩家稍大）
        shield_radius = PLAYER_SIZE // 2 + 8
        
        # 計算防護罩的閃爍效果
        # 使用時間來創建閃爍動畫
        current_time = time.time() * 1000
        time_since_activation = current_time - self.shield_start_time
        
        # 閃爍頻率：每500毫秒閃爍一次
        flash_cycle = (time_since_activation % 1000) / 1000.0
        alpha = int(128 + 127 * abs(flash_cycle - 0.5) * 2)  # 128-255之間變化
        
        # 創建防護罩表面
        shield_surface = pygame.Surface((shield_radius * 2, shield_radius * 2), pygame.SRCALPHA)
        
        # 繪製外圈（較粗的邊框）
        pygame.draw.circle(shield_surface, (PURPLE[0], PURPLE[1], PURPLE[2], alpha), 
                          (shield_radius, shield_radius), shield_radius, 4)
        
        # 繪製內圈（較細的邊框）
        pygame.draw.circle(shield_surface, (255, 255, 255, alpha), 
                          (shield_radius, shield_radius), shield_radius - 2, 2)
        
        # 計算防護罩在螢幕上的位置
        shield_rect = shield_surface.get_rect(center=(center_x, center_y))
        
        # 將防護罩繪製到螢幕上
        screen.blit(shield_surface, shield_rect)
