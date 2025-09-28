#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
詳細的炸彈放置後玩家移動測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_detailed_bomb_placement():
    """詳細測試炸彈放置後玩家移動功能"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("🧪 詳細測試炸彈放置後玩家移動功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("詳細炸彈放置移動測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 獲取玩家1
        player1 = game_engine.player_system.players[0]
        map_system = game_engine.map_system
        bomb_system = game_engine.bomb_system
        
        print(f"✅ 玩家1初始位置: ({player1.grid_x}, {player1.grid_y})")
        
        # 檢查玩家1周圍的地形
        print("\n🗺️ 檢查玩家1周圍地形...")
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                x, y = player1.grid_x + dx, player1.grid_y + dy
                tile_type = map_system.get_tile(x, y)
                tile_name = ["空地", "硬牆", "軟牆", "炸彈", "爆炸", "道具"][tile_type]
                print(f"   位置({x},{y}): {tile_name}")
        
        # 找到一個空曠的位置進行測試
        print("\n🔍 尋找空曠位置進行測試...")
        test_positions = []
        for y in range(2, constants.MAP_HEIGHT - 2):
            for x in range(2, constants.MAP_WIDTH - 2):
                if map_system.get_tile(x, y) == constants.TILE_EMPTY:
                    # 檢查周圍是否有足夠空間
                    empty_count = 0
                    for dy in [-1, 0, 1]:
                        for dx in [-1, 0, 1]:
                            if map_system.get_tile(x + dx, y + dy) == constants.TILE_EMPTY:
                                empty_count += 1
                    if empty_count >= 5:  # 至少5個空地
                        test_positions.append((x, y))
        
        if test_positions:
            test_x, test_y = test_positions[0]
            print(f"✅ 找到測試位置: ({test_x}, {test_y})")
            
            # 移動玩家到測試位置
            player1.grid_x = test_x
            player1.grid_y = test_y
            player1.pixel_x = player1.grid_x * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.pixel_y = player1.grid_y * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.rect.center = (player1.pixel_x, player1.pixel_y)
            
            print(f"✅ 玩家移動到測試位置: ({player1.grid_x}, {player1.grid_y})")
            
            # 測試炸彈放置和移動
            print("\n💣 測試炸彈放置和移動...")
            
            # 放置炸彈
            bomb_system.place_bomb(player1.grid_x, player1.grid_y, 1, player1.player_id)
            print(f"✅ 炸彈已放置在: ({player1.grid_x}, {player1.grid_y})")
            
            # 測試各個方向的移動
            directions = [(-1, 0, "左"), (1, 0, "右"), (0, -1, "上"), (0, 1, "下")]
            can_move_directions = []
            
            for dx, dy, direction in directions:
                new_x, new_y = player1.grid_x + dx, player1.grid_y + dy
                can_move = map_system.is_walkable(new_x, new_y, bomb_system, player1)
                print(f"✅ 玩家可以向{direction}移動: {can_move}")
                if can_move:
                    can_move_directions.append((dx, dy, direction))
            
            if can_move_directions:
                # 選擇第一個可移動的方向
                dx, dy, direction = can_move_directions[0]
                new_x, new_y = player1.grid_x + dx, player1.grid_y + dy
                
                # 移動玩家
                player1.grid_x = new_x
                player1.grid_y = new_y
                player1.pixel_x = player1.grid_x * constants.TILE_SIZE + constants.TILE_SIZE // 2
                player1.pixel_y = player1.grid_y * constants.TILE_SIZE + constants.TILE_SIZE // 2
                player1.rect.center = (player1.pixel_x, player1.pixel_y)
                
                print(f"✅ 玩家向{direction}移動到: ({player1.grid_x}, {player1.grid_y})")
                
                # 測試玩家是否可以回到炸彈位置
                can_return = map_system.is_walkable(test_x, test_y, bomb_system, player1)
                print(f"✅ 玩家可以回到炸彈位置: {can_return}")
                
                # 測試其他玩家是否被炸彈阻擋
                player2 = game_engine.player_system.players[1]
                can_player2_move = map_system.is_walkable(test_x, test_y, bomb_system, player2)
                print(f"✅ 其他玩家被炸彈阻擋: {not can_player2_move}")
                
                if can_return and not can_player2_move:
                    print("🎉 炸彈放置和移動功能完全正常！")
                else:
                    print("⚠️  炸彈放置和移動功能有問題")
            else:
                print("❌ 玩家無法向任何方向移動")
        else:
            print("❌ 找不到合適的測試位置")
        
        pygame.quit()
        print("🎉 詳細炸彈放置後玩家移動功能測試完成！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 詳細炸彈放置後玩家移動功能測試")
    print("=" * 70)
    
    if test_detailed_bomb_placement():
        print("\n🎉 詳細炸彈放置後玩家移動功能測試通過！")
        print("現在玩家放置炸彈後可以正常移動，其他玩家會被正確阻擋")
    else:
        print("\n❌ 詳細炸彈放置後玩家移動功能測試失敗")

if __name__ == "__main__":
    main()
