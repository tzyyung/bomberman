#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
簡單的遊戲測試腳本
"""

import sys
import os

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """測試導入"""
    try:
        print("測試模組導入...")
        
        import pygame
        print("✅ Pygame 導入成功")
        
        import constants
        print("✅ 常數模組導入成功")
        
        from game_engine import GameEngine
        print("✅ 遊戲引擎導入成功")
        
        print("🎉 所有導入測試通過！")
        return True
        
    except Exception as e:
        print(f"❌ 導入失敗: {e}")
        return False

def test_game_creation():
    """測試遊戲創建"""
    try:
        print("\n測試遊戲創建...")
        
        import pygame
        from game_engine import GameEngine
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((832, 704))
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        print("✅ 遊戲引擎創建成功")
        
        pygame.quit()
        print("✅ 遊戲創建測試通過！")
        return True
        
    except Exception as e:
        print(f"❌ 遊戲創建失敗: {e}")
        return False

if __name__ == "__main__":
    print("🎮 炸彈超人遊戲 - 簡單測試")
    print("=" * 40)
    
    if test_imports() and test_game_creation():
        print("\n🎉 所有測試通過！遊戲可以運行！")
        print("運行 'python main.py' 開始遊戲！")
    else:
        print("\n❌ 測試失敗，請檢查錯誤訊息")
