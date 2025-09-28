#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
測試踢炸彈累積功能
驗證踢炸彈道具是否可以累積距離
"""

import pygame
import sys
import os

# 添加src目錄到路徑
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

# 先導入pygame
import pygame
pygame.init()

# 導入常量
from src.constants import *

def test_kick_distance_accumulation():
    """測試踢炸彈距離累積"""
    print("⚽ 測試踢炸彈距離累積...")
    
    try:
        from src.player import Player
        from src.powerup import PowerUp
        
        # 創建玩家
        player = Player(5, 5, 1)
        
        print(f"✅ 玩家創建成功")
        print(f"   初始踢炸彈距離: {player.kick_distance}")
        
        # 測試收集多個踢炸彈道具
        for i in range(3):
            kick_powerup = PowerUp(5, 5, POWERUP_KICK)
            player.collect_powerup(kick_powerup)
            print(f"   收集第{i+1}個踢炸彈道具後，距離: {player.kick_distance}")
        
        # 驗證累積效果
        if player.kick_distance == 3:
            print("✅ 踢炸彈距離累積成功！")
        else:
            print(f"❌ 踢炸彈距離累積失敗，預期3，實際{player.kick_distance}")
            return False
        
        # 測試最大距離限制
        for i in range(5):
            kick_powerup = PowerUp(5, 5, POWERUP_KICK)
            player.collect_powerup(kick_powerup)
        
        print(f"   收集更多道具後，距離: {player.kick_distance}")
        
        if player.kick_distance == 5:
            print("✅ 最大距離限制正常！")
        else:
            print(f"❌ 最大距離限制異常，預期5，實際{player.kick_distance}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False
    finally:
        pygame.quit()

def test_kick_destination_calculation():
    """測試踢炸彈目的地計算"""
    print("\n🎯 測試踢炸彈目的地計算...")
    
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
        
        # 設置踢炸彈距離
        player.kick_distance = 3
        
        # 創建一個簡單的地圖（只有空地）
        map_system.map = [[TILE_EMPTY for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
        
        print(f"✅ 系統初始化成功")
        print(f"   玩家踢炸彈距離: {player.kick_distance}")
        
        # 測試不同方向的踢炸彈目的地計算
        test_cases = [
            (1, 0, "向右"),   # 右
            (-1, 0, "向左"),  # 左
            (0, 1, "向下"),   # 下
            (0, -1, "向上"),  # 上
        ]
        
        for dx, dy, direction in test_cases:
            start_x, start_y = 5, 5
            final_x, final_y = player._calculate_kick_destination(start_x, start_y, dx, dy, map_system, bomb_system)
            distance = abs(final_x - start_x) + abs(final_y - start_y)
            
            print(f"   {direction}: 從({start_x}, {start_y})到({final_x}, {final_y})，距離{distance}格")
            
            # 驗證距離不超過最大距離
            if distance <= player.kick_distance:
                print(f"   ✅ {direction}距離計算正確")
            else:
                print(f"   ❌ {direction}距離計算錯誤")
                return False
        
        print("✅ 踢炸彈目的地計算測試通過！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False
    finally:
        pygame.quit()

def test_kick_bomb_integration():
    """測試踢炸彈整合功能"""
    print("\n🎮 測試踢炸彈整合功能...")
    
    try:
        from src.player import Player
        from src.map_system import MapSystem
        from src.bomb_system import BombSystem
        from src.powerup import PowerUp
        
        # 創建系統
        player = Player(5, 5, 1)
        map_system = MapSystem()
        bomb_system = BombSystem()
        
        # 等待系統初始化
        pygame.time.wait(100)
        
        # 創建地圖
        map_system.map = [[TILE_EMPTY for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
        
        # 收集踢炸彈道具
        kick_powerup = PowerUp(5, 5, POWERUP_KICK)
        player.collect_powerup(kick_powerup)
        
        print(f"✅ 玩家踢炸彈距離: {player.kick_distance}")
        
        # 放置一個炸彈
        bomb = bomb_system.place_bomb(6, 5, 1, 1)  # 在玩家右側
        print(f"✅ 炸彈放置在 (6, 5)")
        
        # 模擬踢炸彈
        print("⚽ 模擬踢炸彈...")
        player._kick_bomb(bomb_system, map_system)
        
        # 檢查炸彈是否被踢動
        if bomb.grid_x != 6 or bomb.grid_y != 5:
            print(f"✅ 炸彈被踢動到 ({bomb.grid_x}, {bomb.grid_y})")
        else:
            print("❌ 炸彈沒有被踢動")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False
    finally:
        pygame.quit()

if __name__ == "__main__":
    print("🎮 踢炸彈累積功能測試")
    print("=" * 50)
    
    # 測試1：距離累積
    test1_passed = test_kick_distance_accumulation()
    
    # 測試2：目的地計算
    test2_passed = test_kick_destination_calculation()
    
    # 測試3：整合功能
    test3_passed = test_kick_bomb_integration()
    
    print("\n" + "=" * 50)
    print("📋 測試結果總結：")
    print(f"  距離累積：{'✅ 通過' if test1_passed else '❌ 失敗'}")
    print(f"  目的地計算：{'✅ 通過' if test2_passed else '❌ 失敗'}")
    print(f"  整合功能：{'✅ 通過' if test3_passed else '❌ 失敗'}")
    
    if test1_passed and test2_passed and test3_passed:
        print("\n🎉 所有測試通過！踢炸彈累積功能正常工作")
    else:
        print("\n⚠️  部分測試失敗，需要檢查代碼")
