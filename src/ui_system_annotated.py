# -*- coding: utf-8 -*-
"""
使用者介面系統 - 詳細註解版本
負責遊戲UI的渲染和管理

功能說明:
- 管理遊戲的所有用戶界面元素
- 處理中文字體載入和渲染
- 提供主選單、遊戲HUD、暫停選單等界面
- 處理玩家信息顯示和面板布局
- 支持多種字體大小和顏色
"""

import pygame  # Pygame遊戲開發庫
import os      # 操作系統相關功能，用於字體路徑檢查
from constants import *  # 導入遊戲常數

class UISystem:
    """
    UI管理系統
    
    這是遊戲中用戶界面的核心類，負責：
    1. 管理所有UI元素的渲染
    2. 處理中文字體載入和渲染
    3. 提供各種遊戲界面
    4. 處理玩家信息顯示
    5. 管理UI布局和樣式
    """
    
    def __init__(self, screen):
        """
        初始化UI系統
        
        Args:
            screen: Pygame顯示表面，用於渲染UI元素
        """
        self.screen = screen  # 保存螢幕引用，用於渲染
        
        # 載入中文字體
        self._load_chinese_fonts()
    
    def _load_chinese_fonts(self):
        """
        載入中文字體
        
        功能:
        1. 嘗試載入多種中文字體
        2. 測試字體是否能正確渲染中文
        3. 提供字體載入失敗的備選方案
        """
        # 根據檢測結果，使用最佳的中文字體
        # 按優先級排序，從最佳到備選
        font_paths = [
            "/System/Library/Fonts/STHeiti Light.ttc",  # macOS 最佳中文字體
            "/System/Library/Fonts/STHeiti Medium.ttc",  # macOS 中文字體備選
            "/System/Library/Fonts/Helvetica.ttc",       # 通用字體
            "/System/Library/Fonts/Arial Unicode.ttf",   # Unicode字體
            "/System/Library/Fonts/PingFang.ttc",        # 蘋方字體
        ]
        
        font_loaded = False  # 字體載入成功標記
        
        # 嘗試載入每種字體
        for font_path in font_paths:
            try:
                if os.path.exists(font_path):  # 檢查字體文件是否存在
                    # 創建不同大小的字體
                    self.font_large = pygame.font.Font(font_path, 48)   # 大字體
                    self.font_medium = pygame.font.Font(font_path, 32)  # 中字體
                    self.font_small = pygame.font.Font(font_path, 24)   # 小字體
                    
                    # 測試中文字符渲染
                    test_surface = self.font_small.render("測試", True, (255, 255, 255))
                    if test_surface.get_width() > 0:  # 檢查是否成功渲染
                        print(f"✅ 成功載入中文字體: {font_path}")
                        font_loaded = True
                        break  # 載入成功，跳出循環
            except Exception as e:
                continue  # 載入失敗，嘗試下一個字體
        
        # 如果所有字體都載入失敗，使用默認字體
        if not font_loaded:
            print("⚠️  無法載入中文字體，使用默認字體")
            self.font_large = pygame.font.Font(None, 48)
            self.font_medium = pygame.font.Font(None, 32)
            self.font_small = pygame.font.Font(None, 24)
    
    def render_menu(self):
        """
        渲染主選單
        
        功能:
        1. 渲染遊戲標題
        2. 顯示開始遊戲提示
        3. 顯示控制說明
        """
        # 背景
        self.screen.fill(BLACK)
        
        # 標題
        title_text = self.font_large.render("炸彈超人", True, WHITE)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        self.screen.blit(title_text, title_rect)
        
        # 開始遊戲提示
        start_text = self.font_medium.render("按任意鍵開始遊戲", True, WHITE)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(start_text, start_rect)
        
        # 控制說明
        controls_text = self.font_small.render("WASD/方向鍵移動，空白鍵/Enter放置炸彈", True, GRAY)
        controls_rect = controls_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(controls_text, controls_rect)
        
        # 特殊能力說明
        special_text = self.font_small.render("B/V踢炸彈，V//遙控引爆（需道具）", True, GRAY)
        special_rect = special_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
        self.screen.blit(special_text, special_rect)
    
    def render_hud(self, players):
        """
        渲染遊戲HUD
        
        Args:
            players: 玩家列表
            
        功能:
        1. 渲染所有存活玩家的信息
        2. 顯示玩家狀態和屬性
        """
        # 渲染玩家資訊
        for i, player in enumerate(players):
            if player.alive:  # 只渲染存活的玩家
                self._render_player_info(player, i)
    
    def _render_player_info(self, player, index):
        """
        渲染單個玩家資訊
        
        Args:
            player: 玩家對象
            index: 玩家索引（用於確定位置）
            
        功能:
        1. 根據玩家索引確定面板位置
        2. 顯示玩家基本屬性
        3. 顯示特殊能力（支持自動換行）
        4. 處理文字超出邊界的問題
        """
        # 玩家資訊位置
        if index == 0:  # 玩家1靠左
            x = 20
        else:  # 玩家2靠右
            x = SCREEN_WIDTH - 250  # 增加面板寬度到250像素，確保有足夠空間
        y = 20
        
        # 玩家名稱
        name_text = self.font_small.render(f"玩家 {player.player_id}", True, WHITE)
        self.screen.blit(name_text, (x, y))
        
        # 生命值
        life_text = self.font_small.render("生命", True, RED)
        self.screen.blit(life_text, (x, y + 25))
        
        # 炸彈數量
        bomb_text = self.font_small.render(f"炸彈: {player.bomb_count}/{player.max_bombs}", True, WHITE)
        self.screen.blit(bomb_text, (x, y + 50))
        
        # 炸彈威力
        power_text = self.font_small.render(f"威力: {player.bomb_power}", True, WHITE)
        self.screen.blit(power_text, (x, y + 75))
        
        # 移動速度
        speed_text = self.font_small.render(f"速度: {player.speed:.1f}", True, WHITE)
        self.screen.blit(speed_text, (x, y + 100))
        
        # 特殊能力
        abilities = []
        if player.kick_distance > 0:
            abilities.append(f"踢炸彈({player.kick_distance}格)")
        if player.can_pierce:
            abilities.append("穿透軟牆")
        if player.can_remote:
            abilities.append("遙控")
        if player.has_shield:
            abilities.append("🛡️防護罩")
        
        if abilities:
            # 檢查能力文字長度，如果太長則分行顯示
            ability_text_str = f"能力: {', '.join(abilities)}"
            ability_text = self.font_small.render(ability_text_str, True, YELLOW)
            
            # 檢查文字是否會超出螢幕邊界
            text_width = ability_text.get_width()
            if x + text_width > SCREEN_WIDTH - 10:  # 留10像素邊距
                # 如果文字太長，分行顯示
                ability_text = self.font_small.render("能力:", True, YELLOW)
                self.screen.blit(ability_text, (x, y + 125))
                
                # 顯示能力列表，每行一個
                for i, ability in enumerate(abilities):
                    ability_item = self.font_small.render(f"  {ability}", True, YELLOW)
                    self.screen.blit(ability_item, (x, y + 125 + 25 * (i + 1)))
            else:
                # 文字不長，正常顯示
                self.screen.blit(ability_text, (x, y + 125))
        else:
            no_ability_text = self.font_small.render("能力: 無", True, GRAY)
            self.screen.blit(no_ability_text, (x, y + 125))
    
    def render_pause_menu(self):
        """
        渲染暫停選單
        
        功能:
        1. 顯示暫停提示
        2. 顯示繼續遊戲說明
        """
        # 半透明背景
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # 暫停文字
        pause_text = self.font_large.render("遊戲暫停", True, WHITE)
        pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(pause_text, pause_rect)
        
        # 繼續遊戲提示
        continue_text = self.font_medium.render("按ESC繼續遊戲", True, WHITE)
        continue_rect = continue_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(continue_text, continue_rect)
    
    def render_game_over(self, winner):
        """
        渲染遊戲結束疊加畫面
        
        Args:
            winner: 獲勝者ID，如果為None則表示平局
            
        功能:
        1. 在遊戲畫面上疊加獲勝信息
        2. 保留完整的遊戲畫面供玩家查看
        3. 只顯示R鍵重新開始選項
        """
        # 半透明背景遮罩（只覆蓋部分區域）
        overlay = pygame.Surface((SCREEN_WIDTH, 200))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, SCREEN_HEIGHT - 200))
        
        # 獲勝者信息
        if winner:
            # 勝利者信息（顯示在螢幕下方）
            win_text = self.font_large.render(f"🎉 玩家 {winner} 獲勝！ 🎉", True, YELLOW)
            win_rect = win_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 120))
            self.screen.blit(win_text, win_rect)
            
            # 獲勝方式說明
            victory_text = self.font_medium.render("成功消滅所有對手！", True, LIGHT_GREEN)
            victory_rect = victory_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 80))
            self.screen.blit(victory_text, victory_rect)
        else:
            # 平局
            draw_text = self.font_large.render("平局！", True, GRAY)
            draw_rect = draw_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 120))
            self.screen.blit(draw_text, draw_rect)
            
            # 平局說明
            draw_desc_text = self.font_medium.render("所有玩家同時被消滅", True, LIGHT_GRAY)
            draw_desc_rect = draw_desc_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 80))
            self.screen.blit(draw_desc_text, draw_desc_rect)
        
        # 重新開始提示
        restart_text = self.font_medium.render("按 R 鍵重新開始遊戲", True, WHITE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 40))
        self.screen.blit(restart_text, restart_rect)
