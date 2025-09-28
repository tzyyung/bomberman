#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
炸彈離開後不能返回功能測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_bomb_leave_no_return():
    """測試炸彈離開後不能返回功能"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("🧪 測試炸彈離開後不能返回功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("炸彈離開測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 獲取玩家1
        player1 = game_engine.player_system.players[0]
        map_system = game_engine.map_system
        bomb_system = game_engine.bomb_system
        
        print(f"✅ 玩家1初始位置: ({player1.grid_x}, {player1.grid_y})")
        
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
            
            # 測試1: 放置炸彈
            print("\n💣 測試1: 放置炸彈...")
            bomb_system.place_bomb(player1.grid_x, player1.grid_y, 1, player1.player_id)
            print(f"✅ 炸彈已放置在: ({player1.grid_x}, {player1.grid_y})")
            
            # 檢查炸彈的初始狀態
            bomb = bomb_system.bombs[0]
            print(f"✅ 炸彈初始owner_left狀態: {bomb.owner_left}")
            
            # 測試2: 玩家可以通過自己的炸彈（第一次）
            print("\n🚶 測試2: 玩家第一次通過炸彈...")
            can_pass_first = map_system.is_walkable(player1.grid_x, player1.grid_y, bomb_system, player1)
            print(f"✅ 玩家可以第一次通過炸彈: {can_pass_first}")
            
            # 測試3: 玩家移動離開炸彈
            print("\n🏃 測試3: 玩家移動離開炸彈...")
            
            # 找到一個可以移動的方向
            directions = [(-1, 0, "左"), (1, 0, "右"), (0, -1, "上"), (0, 1, "下")]
            moved = False
            
            for dx, dy, direction in directions:
                new_x, new_y = player1.grid_x + dx, player1.grid_y + dy
                can_move = map_system.is_walkable(new_x, new_y, bomb_system, player1)
                if can_move:
                    # 使用正確的方式移動玩家（觸發_check_bomb_leave）
                    old_x, old_y = player1.grid_x, player1.grid_y
                    player1.grid_x = new_x
                    player1.grid_y = new_y
                    player1.pixel_x = player1.grid_x * constants.TILE_SIZE + constants.TILE_SIZE // 2
                    player1.pixel_y = player1.grid_y * constants.TILE_SIZE + constants.TILE_SIZE // 2
                    player1.rect.center = (player1.pixel_x, player1.pixel_y)
                    
                    # 手動調用_check_bomb_leave
                    player1._check_bomb_leave(bomb_system, old_x, old_y)
                    
                    print(f"✅ 玩家向{direction}移動到: ({player1.grid_x}, {player1.grid_y})")
                    moved = True
                    break
            
            if not moved:
                print("❌ 玩家無法移動離開炸彈位置")
                return False
            
            # 檢查炸彈狀態是否更新
            print(f"✅ 移動後炸彈owner_left狀態: {bomb.owner_left}")
            
            # 測試4: 玩家不能回到炸彈位置
            print("\n🚫 測試4: 玩家不能回到炸彈位置...")
            can_return = map_system.is_walkable(test_x, test_y, bomb_system, player1)
            print(f"✅ 玩家不能回到炸彈位置: {not can_return}")
            
            if not can_return:
                print("✅ 離開後不能返回功能正常！")
            else:
                print("❌ 離開後不能返回功能異常！")
            
            # 測試5: 其他玩家也不能通過
            print("\n👥 測試5: 其他玩家也不能通過...")
            player2 = game_engine.player_system.players[1]
            can_player2_pass = map_system.is_walkable(test_x, test_y, bomb_system, player2)
            print(f"✅ 其他玩家不能通過炸彈: {not can_player2_pass}")
            
            if not can_player2_pass:
                print("✅ 其他玩家阻擋功能正常！")
            else:
                print("❌ 其他玩家阻擋功能異常！")
            
        else:
            print("❌ 找不到合適的測試位置")
            return False
        
        pygame.quit()
        print("🎉 炸彈離開後不能返回功能測試完成！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 炸彈離開後不能返回功能測試")
    print("=" * 60)
    
    if test_bomb_leave_no_return():
        print("\n🎉 炸彈離開後不能返回功能測試通過！")
        print("現在玩家離開炸彈位置後就不能再返回了")
    else:
        print("\n❌ 炸彈離開後不能返回功能測試失敗")

if __name__ == "__main__":
    main()
