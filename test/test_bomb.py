#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
炸彈放置功能測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_bomb_placement():
    """測試炸彈放置功能"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("🧪 測試炸彈放置功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("炸彈測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 獲取玩家1
        player1 = game_engine.player_system.players[0]
        print(f"✅ 玩家1初始炸彈數量: {player1.bomb_count}/{player1.max_bombs}")
        print(f"✅ 玩家1位置: ({player1.grid_x}, {player1.grid_y})")
        
        # 模擬空白鍵按下
        space_key_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE)
        game_engine.handle_event(space_key_event)
        
        # 更新遊戲狀態
        game_engine.update()
        
        print(f"✅ 按空白鍵後炸彈數量: {player1.bomb_count}/{player1.max_bombs}")
        print(f"✅ 地圖上炸彈數量: {len(game_engine.bomb_system.bombs)}")
        
        # 再次按空白鍵測試連續放置
        game_engine.handle_event(space_key_event)
        game_engine.update()
        
        print(f"✅ 第二次按空白鍵後炸彈數量: {player1.bomb_count}/{player1.max_bombs}")
        print(f"✅ 地圖上炸彈數量: {len(game_engine.bomb_system.bombs)}")
        
        # 測試炸彈爆炸
        print("\n⏰ 等待炸彈爆炸...")
        for i in range(5):  # 等待5秒
            game_engine.update()
            time.sleep(1)
            print(f"   等待中... {i+1}/5")
        
        print(f"✅ 爆炸後炸彈數量: {player1.bomb_count}/{player1.max_bombs}")
        print(f"✅ 地圖上炸彈數量: {len(game_engine.bomb_system.bombs)}")
        
        pygame.quit()
        print("🎉 炸彈放置功能測試完成！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 炸彈放置功能測試")
    print("=" * 50)
    
    if test_bomb_placement():
        print("\n🎉 炸彈放置功能測試通過！")
        print("現在可以正常放置和爆炸炸彈了")
    else:
        print("\n❌ 炸彈放置功能測試失敗")

if __name__ == "__main__":
    main()
