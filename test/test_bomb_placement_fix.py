#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
測試炸彈放置修復
驗證炸彈放置邏輯是否正確檢查地圖和炸彈系統
"""

import pygame
import sys
import os

# 添加src目錄到路徑
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

# 先導入pygame
pygame.init()

# 導入常量
from src.constants import *

def test_bomb_placement_conditions():
    """測試炸彈放置條件檢查"""
    print("💣 測試炸彈放置條件檢查...")
    
    try:
        from src.player import Player
        from src.map_system import MapSystem
        from src.bomb_system import BombSystem
        
        # 創建系統
        player = Player(5, 5, 1)
        map_system = MapSystem()
        bomb_system = BombSystem()
        
        # 等待系統初始化
        pygame.time.wait(100)
        
        print(f"✅ 系統初始化成功")
        print(f"   玩家位置: ({player.grid_x}, {player.grid_y})")
        print(f"   玩家炸彈數量: {player.bomb_count}")
        
        # 測試1：空地放置炸彈
        print("\n🧪 測試1：空地放置炸彈")
        tile_type = map_system.get_tile(player.grid_x, player.grid_y)
        print(f"   地圖瓦片類型: {tile_type} ({'空地' if tile_type == TILE_EMPTY else '非空地'})")
        
        map_can_place = map_system.can_place_bomb(player.grid_x, player.grid_y)
        bomb_can_place = bomb_system.can_place_bomb(player.grid_x, player.grid_y)
        print(f"   地圖系統允許放置: {map_can_place}")
        print(f"   炸彈系統允許放置: {bomb_can_place}")
        
        if map_can_place and bomb_can_place and player.bomb_count > 0:
            print("   ✅ 所有條件滿足，可以放置炸彈")
        else:
            print("   ❌ 條件不滿足，無法放置炸彈")
            return False
        
        # 測試2：放置炸彈後再次檢查
        print("\n🧪 測試2：放置炸彈後再次檢查")
        player._place_bomb(bomb_system, map_system)
        
        # 檢查炸彈是否成功放置
        bomb_placed = False
        for bomb in bomb_system.bombs:
            if bomb.grid_x == player.grid_x and bomb.grid_y == player.grid_y:
                bomb_placed = True
                print(f"   ✅ 炸彈成功放置在 ({bomb.grid_x}, {bomb.grid_y})")
                break
        
        if not bomb_placed:
            print("   ❌ 炸彈放置失敗")
            return False
        
        # 測試3：同一位置再次放置炸彈
        print("\n🧪 測試3：同一位置再次放置炸彈")
        bomb_can_place_again = bomb_system.can_place_bomb(player.grid_x, player.grid_y)
        print(f"   炸彈系統允許再次放置: {bomb_can_place_again}")
        
        if not bomb_can_place_again:
            print("   ✅ 正確阻止在同一位置放置多個炸彈")
        else:
            print("   ❌ 錯誤：允許在同一位置放置多個炸彈")
            return False
        
        # 測試4：在牆壁位置放置炸彈
        print("\n🧪 測試4：在牆壁位置放置炸彈")
        # 找到一個牆壁位置
        wall_x, wall_y = 0, 0  # 通常地圖邊界是牆壁
        tile_type = map_system.get_tile(wall_x, wall_y)
        print(f"   牆壁位置 ({wall_x}, {wall_y}) 瓦片類型: {tile_type}")
        
        map_can_place_wall = map_system.can_place_bomb(wall_x, wall_y)
        bomb_can_place_wall = bomb_system.can_place_bomb(wall_x, wall_y)
        print(f"   地圖系統允許在牆壁放置: {map_can_place_wall}")
        print(f"   炸彈系統允許在牆壁放置: {bomb_can_place_wall}")
        
        if not map_can_place_wall:
            print("   ✅ 正確阻止在牆壁位置放置炸彈")
        else:
            print("   ❌ 錯誤：允許在牆壁位置放置炸彈")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        pygame.quit()

def test_bomb_placement_edge_cases():
    """測試炸彈放置邊界情況"""
    print("\n🎯 測試炸彈放置邊界情況...")
    
    try:
        from src.player import Player
        from src.map_system import MapSystem
        from src.bomb_system import BombSystem
        
        # 創建系統
        player = Player(5, 5, 1)
        map_system = MapSystem()
        bomb_system = BombSystem()
        
        # 等待系統初始化
        pygame.time.wait(100)
        
        # 測試邊界位置
        edge_positions = [
            (0, 0),  # 左上角
            (MAP_WIDTH-1, 0),  # 右上角
            (0, MAP_HEIGHT-1),  # 左下角
            (MAP_WIDTH-1, MAP_HEIGHT-1),  # 右下角
        ]
        
        for x, y in edge_positions:
            print(f"\n📍 測試邊界位置 ({x}, {y})")
            tile_type = map_system.get_tile(x, y)
            map_can_place = map_system.can_place_bomb(x, y)
            bomb_can_place = bomb_system.can_place_bomb(x, y)
            
            print(f"   瓦片類型: {tile_type}")
            print(f"   地圖系統允許: {map_can_place}")
            print(f"   炸彈系統允許: {bomb_can_place}")
            
            # 邊界位置通常是牆壁，應該不能放置炸彈
            if tile_type == TILE_HARD_WALL:
                if not map_can_place:
                    print("   ✅ 正確：牆壁位置不能放置炸彈")
                else:
                    print("   ❌ 錯誤：牆壁位置可以放置炸彈")
                    return False
            else:
                print(f"   ℹ️  非牆壁位置，可以放置炸彈")
        
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False
    finally:
        pygame.quit()

if __name__ == "__main__":
    print("💣 炸彈放置修復測試")
    print("=" * 50)
    
    # 測試1：基本條件檢查
    test1_passed = test_bomb_placement_conditions()
    
    # 測試2：邊界情況
    test2_passed = test_bomb_placement_edge_cases()
    
    print("\n" + "=" * 50)
    print("📋 測試結果總結：")
    print(f"  基本條件檢查：{'✅ 通過' if test1_passed else '❌ 失敗'}")
    print(f"  邊界情況測試：{'✅ 通過' if test2_passed else '❌ 失敗'}")
    
    if test1_passed and test2_passed:
        print("\n🎉 所有測試通過！炸彈放置邏輯修復成功")
    else:
        print("\n⚠️  部分測試失敗，需要進一步檢查")
