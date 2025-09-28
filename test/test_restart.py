#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
遊戲重新開始功能測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_game_restart():
    """測試遊戲重新開始功能"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("🧪 測試遊戲重新開始功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("遊戲重新開始測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 檢查初始玩家數量
        initial_player_count = len(game_engine.player_system.players)
        print(f"✅ 初始玩家數量: {initial_player_count}")
        
        # 模擬遊戲結束
        print("\n💀 模擬遊戲結束...")
        game_engine.game_state = constants.GAME_OVER
        game_engine.winner = 1
        print(f"✅ 遊戲結束，贏家: 玩家{game_engine.winner}")
        
        # 檢查結束後的玩家數量
        end_player_count = len(game_engine.player_system.players)
        print(f"✅ 結束後玩家數量: {end_player_count}")
        
        # 測試重新開始
        print("\n🔄 測試重新開始...")
        game_engine._restart_game()
        
        # 檢查重新開始後的玩家數量
        restart_player_count = len(game_engine.player_system.players)
        print(f"✅ 重新開始後玩家數量: {restart_player_count}")
        
        # 檢查玩家ID是否正確
        player_ids = [player.player_id for player in game_engine.player_system.players]
        print(f"✅ 重新開始後玩家ID: {player_ids}")
        
        # 檢查玩家位置是否正確
        for player in game_engine.player_system.players:
            print(f"   玩家{player.player_id}位置: ({player.grid_x}, {player.grid_y})")
        
        # 檢查炸彈和道具是否清空
        bomb_count = len(game_engine.bomb_system.bombs)
        powerup_count = len(game_engine.powerup_system.powerups)
        print(f"✅ 重新開始後炸彈數量: {bomb_count}")
        print(f"✅ 重新開始後道具數量: {powerup_count}")
        
        # 檢查遊戲狀態
        print(f"✅ 重新開始後遊戲狀態: {game_engine.game_state}")
        print(f"✅ 重新開始後贏家: {game_engine.winner}")
        
        # 驗證結果
        if (restart_player_count == 2 and 
            set(player_ids) == {1, 2} and 
            bomb_count == 0 and 
            powerup_count == 0 and
            game_engine.game_state == constants.GAME_PLAYING and
            game_engine.winner is None):
            print("🎉 重新開始功能完全正常！")
            return True
        else:
            print("❌ 重新開始功能有問題！")
            return False
        
        pygame.quit()
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_multiple_restarts():
    """測試多次重新開始"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("\n🔄 測試多次重新開始...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("多次重新開始測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        # 進行多次重新開始測試
        for i in range(3):
            print(f"\n第{i+1}次重新開始...")
            
            # 模擬遊戲結束
            game_engine.game_state = constants.GAME_OVER
            game_engine.winner = (i % 2) + 1
            
            # 重新開始
            game_engine._restart_game()
            
            # 檢查玩家數量
            player_count = len(game_engine.player_system.players)
            player_ids = [player.player_id for player in game_engine.player_system.players]
            
            print(f"   玩家數量: {player_count}")
            print(f"   玩家ID: {player_ids}")
            
            if player_count != 2 or set(player_ids) != {1, 2}:
                print(f"❌ 第{i+1}次重新開始失敗！")
                return False
        
        print("✅ 多次重新開始測試通過！")
        pygame.quit()
        return True
        
    except Exception as e:
        print(f"❌ 多次重新開始測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 重新開始功能測試")
    print("=" * 60)
    
    success1 = test_game_restart()
    success2 = test_multiple_restarts()
    
    if success1 and success2:
        print("\n🎉 所有重新開始功能測試通過！")
        print("現在重新開始遊戲不會出現重複玩家了")
    else:
        print("\n❌ 重新開始功能測試失敗")

if __name__ == "__main__":
    main()
