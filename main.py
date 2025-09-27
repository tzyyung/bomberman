#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
炸彈超人遊戲 - 主程式入口
使用Pygame開發的經典炸彈超人遊戲

功能說明:
- 初始化Pygame系統
- 創建遊戲視窗和時鐘
- 管理主遊戲迴圈
- 處理用戶輸入和遊戲更新
- 控制遊戲幀率
"""

import pygame  # Pygame遊戲開發庫
import sys     # 系統相關功能
import os      # 操作系統相關功能

# 添加src目錄到Python路徑，解決模塊導入問題
# 這樣可以讓Python找到src目錄下的所有模塊
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# 導入遊戲引擎和常數
from game_engine import GameEngine  # 遊戲引擎，負責整體遊戲邏輯
from constants import *             # 遊戲常數，如螢幕尺寸、FPS等

def main():
    """
    主程式入口點
    
    功能:
    1. 初始化Pygame系統
    2. 創建遊戲視窗
    3. 設置遊戲時鐘
    4. 創建遊戲引擎
    5. 運行主遊戲迴圈
    6. 清理資源並退出
    """
    # 初始化Pygame核心系統
    pygame.init()        # 初始化Pygame所有模塊
    pygame.mixer.init()  # 初始化音效系統
    
    # 創建遊戲視窗
    # SCREEN_WIDTH和SCREEN_HEIGHT在constants.py中定義
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("炸彈超人 - Bomberman")  # 設置視窗標題
    
    # 設置遊戲時鐘，用於控制幀率
    clock = pygame.time.Clock()
    
    # 創建遊戲引擎實例
    # 傳入screen參數，讓引擎可以渲染到視窗上
    game_engine = GameEngine(screen)
    
    # 主遊戲迴圈 - 遊戲的核心循環
    running = True  # 控制遊戲是否繼續運行
    while running:
        # 處理所有Pygame事件（用戶輸入、視窗事件等）
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # 用戶點擊關閉按鈕
                running = False  # 退出遊戲
            else:
                # 將事件傳遞給遊戲引擎處理
                game_engine.handle_event(event)
        
        # 更新遊戲狀態（玩家移動、炸彈爆炸、碰撞檢測等）
        game_engine.update()
        
        # 渲染遊戲畫面到視窗
        game_engine.render()
        
        # 控制幀率為60FPS，確保遊戲運行流暢
        clock.tick(FPS)
    
    # 清理Pygame資源
    pygame.quit()  # 關閉Pygame
    sys.exit()     # 退出程式

# 程式入口點
# 只有直接運行此文件時才會執行main()函數
if __name__ == "__main__":
    main()
