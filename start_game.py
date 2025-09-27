#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
炸彈超人遊戲啟動腳本
包含完整的錯誤處理和狀態檢查
"""

import sys
import os

def check_environment():
    """檢查環境"""
    print("🔍 檢查遊戲環境...")
    
    # 檢查Python版本
    if sys.version_info < (3, 7):
        print("❌ 需要Python 3.7或更高版本")
        return False
    
    print(f"✅ Python {sys.version.split()[0]} 版本符合要求")
    
    # 檢查Pygame
    try:
        import pygame
        print(f"✅ Pygame {pygame.version.ver} 已安裝")
    except ImportError:
        print("❌ Pygame 未安裝，請運行: pip install pygame")
        return False
    
    return True

def check_game_files():
    """檢查遊戲文件"""
    print("\n📁 檢查遊戲文件...")
    
    required_files = [
        'main.py',
        'src/constants.py',
        'src/game_engine.py',
        'src/map_system.py',
        'src/player_system.py',
        'src/player.py',
        'src/bomb_system.py',
        'src/bomb.py',
        'src/powerup_system.py',
        'src/powerup.py',
        'src/ui_system.py',
        'src/audio_system.py'
    ]
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} 缺失")
            return False
    
    return True

def test_game_imports():
    """測試遊戲導入"""
    print("\n🧪 測試遊戲模組導入...")
    
    try:
        # 添加src目錄到Python路徑
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        
        import constants
        print("✅ 常數模組")
        
        from map_system import MapSystem
        print("✅ 地圖系統")
        
        from player_system import PlayerSystem
        print("✅ 玩家系統")
        
        from bomb_system import BombSystem
        print("✅ 炸彈系統")
        
        from powerup_system import PowerUpSystem
        print("✅ 道具系統")
        
        from ui_system import UISystem
        print("✅ UI系統")
        
        from audio_system import AudioSystem
        print("✅ 音效系統")
        
        from game_engine import GameEngine
        print("✅ 遊戲引擎")
        
        return True
        
    except Exception as e:
        print(f"❌ 導入失敗: {e}")
        return False

def start_game():
    """啟動遊戲"""
    print("\n🎮 啟動炸彈超人遊戲...")
    
    try:
        # 添加src目錄到Python路徑
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        
        from game_engine import GameEngine
        from constants import *
        
        import pygame
        
        # 初始化Pygame
        pygame.init()
        pygame.mixer.init()
        
        # 創建遊戲視窗
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("炸彈超人 - Bomberman")
        
        # 設置遊戲時鐘
        clock = pygame.time.Clock()
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        
        print("✅ 遊戲啟動成功！")
        print("🎯 遊戲控制:")
        print("   玩家1: WASD移動，空白鍵放炸彈")
        print("   玩家2: 方向鍵移動，Enter放炸彈")
        print("   ESC: 暫停遊戲")
        print("   關閉視窗退出遊戲")
        
        # 主遊戲迴圈
        running = True
        while running:
            # 處理事件
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                else:
                    game_engine.handle_event(event)
            
            # 更新遊戲狀態
            game_engine.update()
            
            # 渲染畫面
            game_engine.render()
            
            # 控制幀率
            clock.tick(FPS)
        
        # 清理資源
        pygame.quit()
        print("👋 遊戲結束，感謝遊玩！")
        
    except Exception as e:
        print(f"❌ 遊戲啟動失敗: {e}")
        return False
    
    return True

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲啟動器")
    print("=" * 50)
    
    # 檢查環境
    if not check_environment():
        return False
    
    # 檢查文件
    if not check_game_files():
        return False
    
    # 測試導入
    if not test_game_imports():
        return False
    
    print("\n🎉 所有檢查通過！")
    
    # 啟動遊戲
    return start_game()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 遊戲被用戶中斷")
    except Exception as e:
        print(f"\n❌ 發生錯誤: {e}")
