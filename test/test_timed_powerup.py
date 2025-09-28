#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
測試定時道具生成功能
驗證每10秒是否會隨機生成1-3個道具
"""

import pygame
import sys
import os
import time

# 添加src目錄到路徑
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

# 先導入pygame
import pygame
pygame.init()

# 導入常量
from src.constants import *

def test_timed_powerup_spawn():
    """測試定時道具生成"""
    print("🎁 測試定時道具生成功能...")
    
    # 初始化pygame
    pygame.init()
    
    try:
        from src.powerup_system import PowerUpSystem
        from src.map_system import MapSystem
        
        # 創建系統
        powerup_system = PowerUpSystem()
        map_system = MapSystem()
        
        # 等待系統初始化
        pygame.time.wait(100)
        
        # 創建一個簡單的地圖（只有空地）
        map_system.map = [[TILE_EMPTY for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
        
        print("✅ 系統初始化成功")
        print(f"📍 地圖大小: {MAP_WIDTH}x{MAP_HEIGHT}")
        print(f"⏰ 生成間隔: {powerup_system.spawn_interval}秒")
        print(f"🎲 生成數量: {powerup_system.min_spawn_count}-{powerup_system.max_spawn_count}個")
        
        # 模擬多次更新
        print("\n🔄 開始模擬遊戲更新...")
        
        for i in range(12):  # 模擬2分鐘的遊戲時間
            # 更新道具系統
            powerup_system.update(map_system)
            
            # 顯示當前道具數量
            current_count = len(powerup_system.powerups)
            print(f"  第{i+1}次更新: {current_count} 個道具")
            
            # 如果生成了道具，顯示詳細信息
            if current_count > 0:
                for j, powerup in enumerate(powerup_system.powerups):
                    print(f"    道具{j+1}: 類型{powerup.powerup_type}, 位置({powerup.grid_x},{powerup.grid_y})")
            
            # 模擬時間流逝（加速測試）
            powerup_system.last_spawn_time -= 1.0  # 每次減少1秒，加速測試
            
            # 等待一下
            time.sleep(0.1)
        
        print(f"\n📊 最終結果: {len(powerup_system.powerups)} 個道具")
        
        if len(powerup_system.powerups) > 0:
            print("✅ 定時道具生成功能正常工作！")
            return True
        else:
            print("❌ 定時道具生成功能可能有问题")
            return False
            
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False
    finally:
        pygame.quit()

def test_empty_tile_detection():
    """測試空瓦片檢測功能"""
    print("\n🔍 測試空瓦片檢測功能...")
    
    # 初始化pygame
    pygame.init()
    
    try:
        from src.powerup_system import PowerUpSystem
        from src.map_system import MapSystem
        
        # 創建系統
        powerup_system = PowerUpSystem()
        map_system = MapSystem()
        
        # 等待系統初始化
        pygame.time.wait(100)
        
        # 創建一個簡單的地圖
        map_system.map = [[TILE_EMPTY for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
        
        # 在幾個位置放置道具
        powerup_system.spawn_powerup(1, 1)
        powerup_system.spawn_powerup(5, 5)
        powerup_system.spawn_powerup(10, 8)
        
        print(f"📍 放置了 {len(powerup_system.powerups)} 個道具")
        
        # 檢測空瓦片
        empty_tiles = powerup_system.find_empty_tiles(map_system)
        print(f"🔍 找到 {len(empty_tiles)} 個空瓦片")
        
        # 計算理論上的空瓦片數量
        total_tiles = MAP_WIDTH * MAP_HEIGHT
        occupied_tiles = len(powerup_system.powerups)
        expected_empty = total_tiles - occupied_tiles
        
        print(f"📊 理論空瓦片數量: {expected_empty}")
        print(f"📊 實際空瓦片數量: {len(empty_tiles)}")
        
        if len(empty_tiles) == expected_empty:
            print("✅ 空瓦片檢測功能正常工作！")
            return True
        else:
            print("❌ 空瓦片檢測功能有問題")
            return False
            
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False
    finally:
        pygame.quit()

if __name__ == "__main__":
    print("🎮 定時道具生成功能測試")
    print("=" * 50)
    
    # 測試1：空瓦片檢測
    test1_passed = test_empty_tile_detection()
    
    # 測試2：定時生成
    test2_passed = test_timed_powerup_spawn()
    
    print("\n" + "=" * 50)
    print("📋 測試結果總結：")
    print(f"  空瓦片檢測：{'✅ 通過' if test1_passed else '❌ 失敗'}")
    print(f"  定時生成：{'✅ 通過' if test2_passed else '❌ 失敗'}")
    
    if test1_passed and test2_passed:
        print("\n🎉 所有測試通過！定時道具生成功能正常工作")
    else:
        print("\n⚠️  部分測試失敗，需要檢查代碼")
