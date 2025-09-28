#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
炸彈超人遊戲測試腳本
用於驗證遊戲基本功能是否正常
"""

import sys
import os

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_imports():
    """測試所有模組是否能正常導入"""
    try:
        print("正在測試模組導入...")
        
        import pygame
        print("✅ Pygame 導入成功")
        
        import constants
        print("✅ 常數模組導入成功")
        
        from map_system import MapSystem
        print("✅ 地圖系統導入成功")
        
        from player import Player
        print("✅ 玩家類導入成功")
        
        from player_system import PlayerSystem
        print("✅ 玩家系統導入成功")
        
        from bomb import Bomb
        print("✅ 炸彈類導入成功")
        
        from bomb_system import BombSystem
        print("✅ 炸彈系統導入成功")
        
        from powerup import PowerUp
        print("✅ 道具類導入成功")
        
        from powerup_system import PowerUpSystem
        print("✅ 道具系統導入成功")
        
        from ui_system import UISystem
        print("✅ UI系統導入成功")
        
        from audio_system import AudioSystem
        print("✅ 音效系統導入成功")
        
        from game_engine import GameEngine
        print("✅ 遊戲引擎導入成功")
        
        print("\n🎉 所有模組導入測試通過！")
        return True
        
    except ImportError as e:
        print(f"❌ 導入錯誤: {e}")
        return False
    except Exception as e:
        print(f"❌ 其他錯誤: {e}")
        return False

def test_basic_functionality():
    """測試基本功能"""
    try:
        print("\n正在測試基本功能...")
        
        import pygame
        pygame.init()
        
        # 測試地圖系統
        from map_system import MapSystem
        map_system = MapSystem()
        map_system.generate_map()
        print("✅ 地圖生成成功")
        
        # 測試玩家系統
        from player_system import PlayerSystem
        player_system = PlayerSystem()
        player_system.add_player(1, 1, 1)
        print("✅ 玩家創建成功")
        
        # 測試炸彈系統
        from bomb_system import BombSystem
        bomb_system = BombSystem()
        bomb_system.place_bomb(5, 5, 2, 1)
        print("✅ 炸彈放置成功")
        
        # 測試道具系統
        from powerup_system import PowerUpSystem
        powerup_system = PowerUpSystem()
        powerup_system.spawn_powerup(3, 3)
        print("✅ 道具生成成功")
        
        pygame.quit()
        print("✅ 基本功能測試通過！")
        return True
        
    except Exception as e:
        print(f"❌ 功能測試失敗: {e}")
        return False

def main():
    """主測試函數"""
    print("🎮 炸彈超人遊戲測試")
    print("=" * 40)
    
    # 測試導入
    if not test_imports():
        print("\n❌ 導入測試失敗，請檢查依賴安裝")
        return False
    
    # 測試基本功能
    if not test_basic_functionality():
        print("\n❌ 功能測試失敗")
        return False
    
    print("\n🎉 所有測試通過！遊戲可以正常運行。")
    print("\n運行 'python main.py' 開始遊戲！")
    return True

if __name__ == "__main__":
    main()
