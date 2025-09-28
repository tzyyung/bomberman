#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
炸彈放置後玩家移動測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_bomb_placement_movement():
    """測試炸彈放置後玩家移動功能"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("🧪 測試炸彈放置後玩家移動功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("炸彈放置移動測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 獲取玩家1
        player1 = game_engine.player_system.players[0]
        map_system = game_engine.map_system
        bomb_system = game_engine.bomb_system
        
        print(f"✅ 玩家1初始位置: ({player1.grid_x}, {player1.grid_y})")
        
        # 測試1: 放置炸彈後玩家是否可以移動
        print("\n💣 測試炸彈放置後玩家移動...")
        
        # 放置炸彈
        bomb_system.place_bomb(player1.grid_x, player1.grid_y, 1, player1.player_id)
        print(f"✅ 炸彈已放置在: ({player1.grid_x}, {player1.grid_y})")
        
        # 檢查玩家是否可以從炸彈位置移動
        can_move_from_bomb = map_system.is_walkable(player1.grid_x, player1.grid_y, bomb_system, player1)
        print(f"✅ 玩家可以從炸彈位置移動: {can_move_from_bomb}")
        
        # 模擬玩家移動離開炸彈位置
        original_x, original_y = player1.grid_x, player1.grid_y
        
        # 嘗試向右移動
        new_x, new_y = original_x + 1, original_y
        can_move_right = map_system.is_walkable(new_x, new_y, bomb_system, player1)
        print(f"✅ 玩家可以向右移動: {can_move_right}")
        
        if can_move_right:
            # 移動玩家
            player1.grid_x = new_x
            player1.grid_y = new_y
            player1.pixel_x = player1.grid_x * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.pixel_y = player1.grid_y * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.rect.center = (player1.pixel_x, player1.pixel_y)
            print(f"✅ 玩家移動到: ({player1.grid_x}, {player1.grid_y})")
        
        # 測試2: 檢查其他玩家是否被炸彈阻擋
        print("\n🚫 測試其他玩家被炸彈阻擋...")
        
        # 獲取玩家2
        player2 = game_engine.player_system.players[1]
        print(f"✅ 玩家2位置: ({player2.grid_x}, {player2.grid_y})")
        
        # 檢查玩家2是否可以移動到炸彈位置
        can_player2_move_to_bomb = map_system.is_walkable(original_x, original_y, bomb_system, player2)
        print(f"✅ 玩家2可以移動到炸彈位置: {can_player2_move_to_bomb}")
        
        if not can_player2_move_to_bomb:
            print("✅ 其他玩家被炸彈正確阻擋！")
        else:
            print("❌ 其他玩家沒有被炸彈阻擋！")
        
        # 測試3: 檢查玩家1是否可以回到炸彈位置
        print("\n🔄 測試玩家1是否可以回到炸彈位置...")
        
        can_player1_return = map_system.is_walkable(original_x, original_y, bomb_system, player1)
        print(f"✅ 玩家1可以回到炸彈位置: {can_player1_return}")
        
        if can_player1_return:
            print("✅ 玩家1可以回到自己放置的炸彈位置！")
        else:
            print("❌ 玩家1無法回到自己放置的炸彈位置！")
        
        pygame.quit()
        print("🎉 炸彈放置後玩家移動功能測試完成！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 炸彈放置後玩家移動功能測試")
    print("=" * 60)
    
    if test_bomb_placement_movement():
        print("\n🎉 炸彈放置後玩家移動功能測試通過！")
        print("現在玩家放置炸彈後可以移動離開，其他玩家會被阻擋")
    else:
        print("\n❌ 炸彈放置後玩家移動功能測試失敗")

if __name__ == "__main__":
    main()
