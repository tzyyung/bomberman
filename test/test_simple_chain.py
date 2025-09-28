#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
簡單的炸彈連鎖爆炸測試
直接測試BombSystem的連鎖爆炸邏輯
"""

import sys
import os

# 添加src目錄到路徑
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

# 先導入pygame
import pygame
pygame.init()

# 然後導入其他模組
from src.constants import *
from src.bomb_system import BombSystem

# 確保Bomb類能正確導入常量
import src.bomb

def test_chain_explosion_logic():
    """測試連鎖爆炸邏輯"""
    print("🧪 測試炸彈連鎖爆炸邏輯...")
    
    # 創建炸彈系統
    bomb_system = BombSystem()
    
    # 手動創建一些炸彈
    print("📍 創建測試炸彈...")
    
    # 創建炸彈1（中心）
    bomb1 = bomb_system.place_bomb(6, 5, 2, 1)
    print(f"  炸彈1: 位置(6,5), 威力2, 擁有者1")
    
    # 創建炸彈2（在爆炸範圍內）
    bomb2 = bomb_system.place_bomb(6, 3, 1, 2)
    print(f"  炸彈2: 位置(6,3), 威力1, 擁有者2")
    
    # 創建炸彈3（在爆炸範圍內）
    bomb3 = bomb_system.place_bomb(8, 5, 1, 1)
    print(f"  炸彈3: 位置(8,5), 威力1, 擁有者1")
    
    # 創建炸彈4（不在爆炸範圍內）
    bomb4 = bomb_system.place_bomb(1, 1, 1, 1)
    print(f"  炸彈4: 位置(1,1), 威力1, 擁有者1（不應該被引爆）")
    
    print(f"\n📊 初始炸彈數量: {len(bomb_system.bombs)}")
    
    # 模擬炸彈1的爆炸範圍
    explosion_tiles = [(6, 5), (6, 4), (6, 3), (6, 6), (5, 5), (7, 5), (8, 5)]
    print(f"💥 炸彈1的爆炸範圍: {explosion_tiles}")
    
    # 測試連鎖爆炸檢查
    print("\n🔍 檢查連鎖爆炸...")
    bombs_to_explode = []
    
    for bomb in bomb_system.bombs:
        if not bomb.exploded:
            for x, y in explosion_tiles:
                if bomb.grid_x == x and bomb.grid_y == y:
                    bombs_to_explode.append(bomb)
                    print(f"  找到炸彈在爆炸範圍內: 位置({bomb.grid_x},{bomb.grid_y})")
                    break
    
    print(f"\n📊 應該被引爆的炸彈數量: {len(bombs_to_explode)}")
    
    # 預期結果
    expected_bombs = [bomb2, bomb3]  # bomb1是引爆者，bomb4不在範圍內
    print(f"🎯 預期被引爆的炸彈: bomb2(6,3), bomb3(8,5)")
    
    # 檢查結果
    success = len(bombs_to_explode) == 2
    if success:
        print("✅ 連鎖爆炸邏輯測試通過！")
    else:
        print("❌ 連鎖爆炸邏輯測試失敗！")
        print(f"   預期2個炸彈，實際找到{len(bombs_to_explode)}個")
    
    return success

def test_chain_explosion_integration():
    """測試連鎖爆炸整合"""
    print("\n🧪 測試連鎖爆炸整合...")
    
    # 創建炸彈系統
    bomb_system = BombSystem()
    
    # 創建一個簡單的地圖系統（模擬）
    class MockMapSystem:
        def __init__(self):
            self.map = [[TILE_EMPTY for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
        
        def get_tile(self, x, y):
            if 0 <= x < MAP_WIDTH and 0 <= y < MAP_HEIGHT:
                return self.map[y][x]
            return TILE_HARD_WALL
        
        def set_tile(self, x, y, tile_type):
            if 0 <= x < MAP_WIDTH and 0 <= y < MAP_HEIGHT:
                self.map[y][x] = tile_type
        
        def destroy_soft_wall(self, x, y, powerup_system):
            pass
    
    # 創建模擬系統
    map_system = MockMapSystem()
    
    # 放置炸彈
    bomb1 = bomb_system.place_bomb(6, 5, 2, 1)
    bomb2 = bomb_system.place_bomb(6, 3, 1, 2)
    bomb3 = bomb_system.place_bomb(8, 5, 1, 1)
    bomb4 = bomb_system.place_bomb(1, 1, 1, 1)
    
    print(f"📍 放置了 {len(bomb_system.bombs)} 個炸彈")
    
    # 手動引爆炸彈1
    print("💥 引爆炸彈1...")
    bomb1.explode_immediately()
    
    # 模擬幾幀更新
    print("🔄 模擬遊戲更新...")
    for frame in range(5):
        bomb_system.update(map_system, None, None)
        remaining = len(bomb_system.bombs)
        print(f"  第{frame+1}幀: 剩餘 {remaining} 個炸彈")
        
        if remaining <= 1:  # 應該只剩下bomb4
            break
    
    # 檢查結果
    final_count = len(bomb_system.bombs)
    print(f"\n📊 最終炸彈數量: {final_count}")
    
    if final_count == 1:
        print("✅ 連鎖爆炸整合測試通過！")
        print("   - 炸彈1引爆了炸彈2和炸彈3")
        print("   - 炸彈4沒有被引爆（正確）")
    else:
        print("❌ 連鎖爆炸整合測試失敗！")
        print(f"   預期剩餘1個炸彈，實際剩餘{final_count}個")
    
    return final_count == 1

if __name__ == "__main__":
    print("🎮 炸彈連鎖爆炸功能測試")
    print("=" * 50)
    
    # 測試1：連鎖爆炸邏輯
    test1_passed = test_chain_explosion_logic()
    
    # 測試2：連鎖爆炸整合
    test2_passed = test_chain_explosion_integration()
    
    print("\n" + "=" * 50)
    print("📋 測試結果總結：")
    print(f"  連鎖爆炸邏輯：{'✅ 通過' if test1_passed else '❌ 失敗'}")
    print(f"  連鎖爆炸整合：{'✅ 通過' if test2_passed else '❌ 失敗'}")
    
    if test1_passed and test2_passed:
        print("\n🎉 所有測試通過！連鎖爆炸功能正常工作")
    else:
        print("\n⚠️  部分測試失敗，需要檢查代碼")
    
    pygame.quit()
