# -*- coding: utf-8 -*-
"""
遊戲引擎核心類
負責管理遊戲狀態、更新和渲染

功能說明:
- 管理遊戲狀態轉換（選單、遊戲中、暫停、結束）
- 協調各個子系統的更新和渲染
- 處理用戶輸入事件
- 管理碰撞檢測和遊戲邏輯
- 控制遊戲重啟和重置
"""

import pygame  # Pygame遊戲開發庫
from constants import *  # 導入遊戲常數
from map_system import MapSystem  # 地圖系統
from player_system import PlayerSystem  # 玩家管理系統
from bomb_system import BombSystem  # 炸彈管理系統
from powerup_system import PowerUpSystem  # 道具管理系統
from ui_system import UISystem  # UI系統
from audio_system import AudioSystem  # 音效系統

class GameEngine:
    """
    遊戲引擎主類
    
    這是整個遊戲的核心控制器，負責：
    1. 管理遊戲狀態
    2. 協調各個子系統
    3. 處理用戶輸入
    4. 更新遊戲邏輯
    5. 渲染遊戲畫面
    """
    
    def __init__(self, screen):
        """
        初始化遊戲引擎
        
        Args:
            screen: Pygame顯示表面，用於渲染遊戲畫面
        """
        self.screen = screen  # 保存螢幕引用，用於渲染
        self.clock = pygame.time.Clock()  # 遊戲時鐘，用於控制幀率
        self.running = True  # 遊戲運行狀態標誌
        self.game_state = GAME_MENU  # 當前遊戲狀態，初始為主選單
        self.winner = None  # 獲勝者ID，用於遊戲結束時顯示
        
        # 初始化各個子系統
        # 每個系統負責遊戲的不同方面
        self.map_system = MapSystem()  # 地圖系統：管理地圖生成和碰撞檢測
        self.player_system = PlayerSystem()  # 玩家系統：管理玩家角色
        self.bomb_system = BombSystem()  # 炸彈系統：管理炸彈放置和爆炸
        self.powerup_system = PowerUpSystem()  # 道具系統：管理道具生成和收集
        self.ui_system = UISystem(screen)  # UI系統：管理用戶界面
        self.audio_system = AudioSystem()  # 音效系統：管理音效和音樂
        
        # 初始化遊戲狀態
        self._init_game()
    
    def _init_game(self):
        """
        初始化遊戲狀態
        
        功能:
        1. 生成遊戲地圖
        2. 創建玩家角色
        3. 播放背景音樂
        """
        # 生成遊戲地圖
        # 地圖包含硬牆、軟牆和空地
        self.map_system.generate_map()
        
        # 添加兩個玩家到遊戲中
        # 玩家1放置在左上角 (1, 1)
        self.player_system.add_player(1, 1, 1)
        # 玩家2放置在右下角 (MAP_WIDTH-2, MAP_HEIGHT-2)
        self.player_system.add_player(MAP_WIDTH - 2, MAP_HEIGHT - 2, 2)
        
        # 播放背景音樂
        # 如果音樂被啟用的話
        self.audio_system.play_background_music()
    
    def handle_event(self, event):
        """
        處理遊戲事件
        
        Args:
            event: Pygame事件對象
            
        功能:
        1. 處理鍵盤輸入
        2. 管理遊戲狀態轉換
        3. 控制音效開關
        4. 將事件傳遞給子系統
        """
        if event.type == pygame.KEYDOWN:  # 處理按鍵按下事件
            if self.game_state == GAME_MENU:
                # 主選單狀態：按任意鍵開始遊戲
                self.game_state = GAME_PLAYING
                print("🎮 遊戲開始！")
                
            elif event.key == pygame.K_ESCAPE:  # ESC鍵處理
                if self.game_state == GAME_PLAYING:
                    # 遊戲中按ESC暫停
                    self.game_state = GAME_PAUSED
                elif self.game_state == GAME_PAUSED:
                    # 暫停中按ESC繼續遊戲
                    self.game_state = GAME_PLAYING
                    
            elif event.key == pygame.K_r and self.game_state == GAME_OVER:
                # 遊戲結束時按R重新開始
                self._restart_game()
                
            elif event.key == pygame.K_ESCAPE and self.game_state == GAME_OVER:
                # 遊戲結束時按ESC退出遊戲
                print("👋 遊戲退出")
                pygame.quit()
                exit()
                
            elif event.key == pygame.K_m:
                # M鍵：切換背景音樂開關
                music_enabled = self.audio_system.toggle_background_music()
                print(f"🎵 背景音樂: {'開啟' if music_enabled else '關閉'}")
                
            elif event.key == pygame.K_s:
                # S鍵：切換音效開關
                sound_enabled = self.audio_system.toggle_sound_effects()
                print(f"🔊 音效: {'開啟' if sound_enabled else '關閉'}")
        
        # 將事件傳遞給玩家系統處理
        # 只有在遊戲進行中才處理玩家輸入
        if self.game_state == GAME_PLAYING:
            self.player_system.handle_event(event)
    
    def update(self):
        """
        更新遊戲狀態
        
        功能:
        1. 更新所有子系統
        2. 恢復玩家炸彈數量
        3. 檢查碰撞
        4. 檢查遊戲結束條件
        """
        if self.game_state == GAME_PLAYING:  # 只在遊戲進行中更新
            # 更新各個子系統
            # 玩家系統：處理移動、炸彈放置、道具收集
            self.player_system.update(self.map_system, self.bomb_system, self.powerup_system, self.audio_system)
            # 炸彈系統：處理炸彈爆炸、連鎖反應
            self.bomb_system.update(self.map_system, self.powerup_system, self.audio_system, self.player_system)
            # 道具系統：更新道具狀態
            self.powerup_system.update(self.map_system)
            
            # 恢復玩家炸彈數量
            # 確保玩家可以重新放置炸彈
            self._restore_bomb_counts()
            
            # 檢查各種碰撞
            # 包括玩家與爆炸、玩家與道具的碰撞
            self._check_collisions()
            
            # 檢查遊戲是否結束
            # 當只剩一個或沒有玩家存活時結束遊戲
            self._check_game_over()
    
    def render(self):
        """
        渲染遊戲畫面
        
        功能:
        1. 清空螢幕
        2. 根據遊戲狀態渲染不同內容
        3. 更新顯示
        """
        # 清空螢幕，用黑色填充
        self.screen.fill(BLACK)
        
        if self.game_state == GAME_MENU:
            # 主選單狀態：渲染選單界面
            self.ui_system.render_menu()
            
        elif self.game_state == GAME_PLAYING:
            # 遊戲進行中：渲染遊戲內容
            # 注意渲染順序很重要，後渲染的會覆蓋先渲染的
            
            # 1. 渲染地圖（最底層）
            self.map_system.render(self.screen)
            
            # 2. 渲染道具（在地圖之上）
            self.powerup_system.render(self.screen)
            
            # 3. 渲染炸彈（在道具之上）
            self.bomb_system.render(self.screen)
            
            # 4. 渲染玩家（在最上層）
            self.player_system.render(self.screen)
            
            # 5. 渲染UI（覆蓋在遊戲內容之上）
            self.ui_system.render_hud(self.player_system.players)
            
        elif self.game_state == GAME_PAUSED:
            # 暫停狀態：渲染暫停選單
            self.ui_system.render_pause_menu()
            
        elif self.game_state == GAME_OVER:
            # 遊戲結束：先渲染遊戲畫面，再疊加獲勝信息
            # 1. 渲染地圖（最底層）
            self.map_system.render(self.screen)
            
            # 2. 渲染道具（在地圖之上）
            self.powerup_system.render(self.screen)
            
            # 3. 渲染炸彈（在道具之上）
            self.bomb_system.render(self.screen)
            
            # 4. 渲染玩家（在最上層）
            self.player_system.render(self.screen)
            
            # 5. 渲染UI（覆蓋在遊戲內容之上）
            self.ui_system.render_hud(self.player_system.players)
            
            # 6. 疊加獲勝畫面
            self.ui_system.render_game_over(self.winner)
        
        # 更新顯示，將渲染的內容顯示到螢幕上
        pygame.display.flip()
    
    def _check_collisions(self):
        """
        檢查碰撞
        
        功能:
        1. 檢查玩家與炸彈爆炸的碰撞
        2. 檢查玩家與道具的碰撞
        3. 處理碰撞後的效果
        """
        # 檢查每個存活的玩家
        for player in self.player_system.players:
            if player.alive:  # 只檢查存活的玩家
                # 檢查玩家是否與炸彈爆炸區域碰撞
                if self.bomb_system.check_explosion_collision(player.rect):
                    # 檢查玩家是否有防護罩保護
                    if player.die():  # 如果玩家死亡（沒有防護罩）
                        self.audio_system.play_death_sound()  # 播放死亡音效
                
                # 檢查玩家是否與道具碰撞
                powerup = self.powerup_system.check_collision(player.rect)
                if powerup:  # 如果碰撞到道具
                    player.collect_powerup(powerup)  # 玩家收集道具
                    self.powerup_system.remove_powerup(powerup)  # 移除道具
                    self.audio_system.play_powerup_sound()  # 播放收集音效
    
    def _restore_bomb_counts(self):
        """
        恢復玩家的炸彈數量
        
        功能:
        1. 計算每個玩家當前放置的炸彈數量
        2. 根據已放置的炸彈數量恢復可用炸彈數
        3. 確保玩家可以重新放置炸彈
        """
        for player in self.player_system.players:
            if player.alive:  # 只處理存活的玩家
                # 計算該玩家當前放置的炸彈數量
                current_bombs = 0
                for bomb in self.bomb_system.bombs:
                    # 檢查炸彈是否屬於該玩家且未爆炸
                    if bomb.owner_id == player.player_id and not bomb.exploded:
                        current_bombs += 1
                
                # 恢復炸彈數量 = 最大炸彈數 - 當前已放置的炸彈數
                new_bomb_count = player.max_bombs - current_bombs
                if new_bomb_count != player.bomb_count:  # 如果數量有變化
                    player.bomb_count = new_bomb_count
                    print(f"玩家{player.player_id}炸彈數量恢復: {player.bomb_count}/{player.max_bombs}")
    
    def _check_game_over(self):
        """
        檢查遊戲結束條件
        
        功能:
        1. 統計存活的玩家數量
        2. 判斷遊戲是否應該結束
        3. 設置獲勝者
        """
        # 獲取所有存活的玩家
        alive_players = [p for p in self.player_system.players if p.alive]
        
        if len(alive_players) <= 1:  # 如果存活玩家少於等於1個
            self.game_state = GAME_OVER  # 遊戲結束
            if len(alive_players) == 1:
                # 如果只有一個玩家存活，該玩家獲勝
                self.winner = alive_players[0].player_id
                # 播放勝利音效
                self.audio_system.play_victory_sound()
                print(f"🎉 玩家 {self.winner} 獲勝！")
            else:
                # 如果沒有玩家存活，平局
                self.winner = None
                print("🤝 平局！所有玩家同時被消滅")
    
    def _restart_game(self):
        """
        重新開始遊戲
        
        功能:
        1. 重置所有系統到初始狀態
        2. 重新初始化遊戲
        3. 設置遊戲狀態為進行中
        """
        # 重置所有系統到初始狀態
        self._reset_all_systems()
        # 重新初始化遊戲
        self._init_game()
        # 設置遊戲狀態為進行中
        self.game_state = GAME_PLAYING
        print("🔄 遊戲重新開始！")
    
    def _reset_all_systems(self):
        """
        重置所有系統到初始狀態
        
        功能:
        1. 清空所有玩家
        2. 清空所有炸彈
        3. 清空所有道具
        4. 重新生成地圖
        5. 重置遊戲狀態
        """
        # 清空玩家列表
        self.player_system.players.clear()
        self.player_system.player_count = 0
        
        # 清空炸彈列表
        self.bomb_system.bombs.clear()
        self.bomb_system.explosions.clear()
        
        # 清空道具列表
        self.powerup_system.powerups.clear()
        
        # 重新生成地圖
        self.map_system.generate_map()
        
        # 重置遊戲狀態
        self.winner = None
