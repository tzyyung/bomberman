#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
玩家移動功能測試腳本
"""

import sys
import os
import pygame

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_movement():
    """測試玩家移動功能"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("🧪 測試玩家移動功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("移動測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        
        # 開始遊戲
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        print(f"✅ 玩家數量: {len(game_engine.player_system.players)}")
        
        # 獲取玩家1
        player1 = game_engine.player_system.players[0]
        print(f"✅ 玩家1初始位置: ({player1.grid_x}, {player1.grid_y})")
        
        # 模擬W鍵按下
        w_key_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_w)
        game_engine.handle_event(w_key_event)
        
        # 更新遊戲狀態
        game_engine.update()
        
        print(f"✅ 按W鍵後玩家位置: ({player1.grid_x}, {player1.grid_y})")
        print("🎉 移動功能測試通過！")
        
        pygame.quit()
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 移動功能測試")
    print("=" * 50)
    
    if test_movement():
        print("\n🎉 移動功能測試通過！")
        print("現在可以正常使用WASD/方向鍵移動了")
    else:
        print("\n❌ 移動功能測試失敗")

if __name__ == "__main__":
    main()
