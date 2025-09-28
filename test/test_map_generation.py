#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
地圖生成測試腳本
"""

import sys
import os
import pygame

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_map_generation():
    """測試地圖生成功能"""
    try:
        from map_system import MapSystem
        import constants
        
        print("🧪 測試地圖生成功能...")
        
        # 初始化Pygame
        pygame.init()
        
        # 創建地圖系統
        map_system = MapSystem()
        
        print("✅ 地圖系統創建成功")
        
        # 生成地圖
        print("\n🗺️ 生成地圖...")
        map_system.generate_map()
        
        # 檢查玩家1周圍區域（1,1）
        print("\n👤 檢查玩家1周圍區域 (1,1):")
        player1_clear = True
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                x, y = 1 + dx, 1 + dy
                tile_type = map_system.get_tile(x, y)
                tile_name = ["空地", "硬牆", "軟牆", "炸彈", "爆炸", "道具"][tile_type]
                print(f"   位置({x},{y}): {tile_name}")
                if tile_type == constants.TILE_SOFT_WALL:
                    player1_clear = False
                    print(f"   ❌ 玩家1周圍有軟牆！")
        
        if player1_clear:
            print("✅ 玩家1周圍區域清理完成")
        else:
            print("❌ 玩家1周圍區域清理失敗")
        
        # 檢查玩家2周圍區域（11,9）
        print("\n👤 檢查玩家2周圍區域 (11,9):")
        player2_clear = True
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                x, y = 11 + dx, 9 + dy
                tile_type = map_system.get_tile(x, y)
                tile_name = ["空地", "硬牆", "軟牆", "炸彈", "爆炸", "道具"][tile_type]
                print(f"   位置({x},{y}): {tile_name}")
                if tile_type == constants.TILE_SOFT_WALL:
                    player2_clear = False
                    print(f"   ❌ 玩家2周圍有軟牆！")
        
        if player2_clear:
            print("✅ 玩家2周圍區域清理完成")
        else:
            print("❌ 玩家2周圍區域清理失敗")
        
        # 檢查地圖整體結構
        print("\n📊 地圖統計:")
        empty_count = 0
        hard_wall_count = 0
        soft_wall_count = 0
        
        for y in range(constants.MAP_HEIGHT):
            for x in range(constants.MAP_WIDTH):
                tile_type = map_system.get_tile(x, y)
                if tile_type == constants.TILE_EMPTY:
                    empty_count += 1
                elif tile_type == constants.TILE_HARD_WALL:
                    hard_wall_count += 1
                elif tile_type == constants.TILE_SOFT_WALL:
                    soft_wall_count += 1
        
        print(f"   空地: {empty_count}")
        print(f"   硬牆: {hard_wall_count}")
        print(f"   軟牆: {soft_wall_count}")
        
        # 測試多次生成
        print("\n🔄 測試多次地圖生成...")
        all_clear = True
        for i in range(5):
            map_system.generate_map()
            
            # 檢查玩家1周圍
            for dy in range(-1, 2):
                for dx in range(-1, 2):
                    x, y = 1 + dx, 1 + dy
                    if map_system.get_tile(x, y) == constants.TILE_SOFT_WALL:
                        all_clear = False
                        print(f"   第{i+1}次生成：玩家1周圍有軟牆")
                        break
                if not all_clear:
                    break
            
            # 檢查玩家2周圍
            for dy in range(-1, 2):
                for dx in range(-1, 2):
                    x, y = 11 + dx, 9 + dy
                    if map_system.get_tile(x, y) == constants.TILE_SOFT_WALL:
                        all_clear = False
                        print(f"   第{i+1}次生成：玩家2周圍有軟牆")
                        break
                if not all_clear:
                    break
        
        if all_clear:
            print("✅ 多次地圖生成測試通過")
        else:
            print("❌ 多次地圖生成測試失敗")
        
        pygame.quit()
        
        if player1_clear and player2_clear and all_clear:
            print("\n🎉 地圖生成功能完全正常！")
            return True
        else:
            print("\n❌ 地圖生成功能有問題！")
            return False
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_player_movement_space():
    """測試玩家移動空間"""
    try:
        from map_system import MapSystem
        from player import Player
        import constants
        
        print("\n🚶 測試玩家移動空間...")
        
        # 初始化Pygame
        pygame.init()
        
        # 創建地圖系統
        map_system = MapSystem()
        map_system.generate_map()
        
        # 創建玩家
        player1 = Player(1, 1, 1)
        player2 = Player(11, 9, 2)
        
        # 測試玩家1的移動空間
        print("👤 測試玩家1移動空間:")
        player1_moves = 0
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                x, y = player1.grid_x + dx, player1.grid_y + dy
                if map_system.is_walkable(x, y):
                    player1_moves += 1
                    print(f"   可移動到: ({x}, {y})")
        
        print(f"   玩家1可移動位置數: {player1_moves}")
        
        # 測試玩家2的移動空間
        print("👤 測試玩家2移動空間:")
        player2_moves = 0
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                x, y = player2.grid_x + dx, player2.grid_y + dy
                if map_system.is_walkable(x, y):
                    player2_moves += 1
                    print(f"   可移動到: ({x}, {y})")
        
        print(f"   玩家2可移動位置數: {player2_moves}")
        
        # 檢查是否有足夠的移動空間
        if player1_moves >= 3 and player2_moves >= 3:
            print("✅ 玩家有足夠的移動空間")
            return True
        else:
            print("❌ 玩家移動空間不足")
            return False
        
    except Exception as e:
        print(f"❌ 移動空間測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 地圖生成測試")
    print("=" * 60)
    
    success1 = test_map_generation()
    success2 = test_player_movement_space()
    
    if success1 and success2:
        print("\n🎉 所有地圖生成測試通過！")
        print("現在地圖生成時玩家周圍不會有軟牆阻擋移動")
    else:
        print("\n❌ 地圖生成測試失敗")

if __name__ == "__main__":
    main()
