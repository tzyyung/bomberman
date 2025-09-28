#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
測試炸彈連鎖爆炸功能
驗證當一個炸彈爆炸時，爆炸範圍內的其他炸彈也會被引爆
"""

import pygame
import sys
import os

# 添加src目錄到路徑
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from src.constants import *
from src.bomb_system import BombSystem
from src.map_system import MapSystem
from src.powerup_system import PowerUpSystem
from src.audio_system import AudioSystem

def test_chain_explosion():
    """測試連鎖爆炸功能"""
    print("🧪 開始測試炸彈連鎖爆炸功能...")
    
    # 初始化pygame
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("炸彈連鎖爆炸測試")
    
    # 創建系統
    map_system = MapSystem()
    bomb_system = BombSystem()
    powerup_system = PowerUpSystem()
    audio_system = AudioSystem()
    
    # 等待一下讓系統完全初始化
    pygame.time.wait(100)
    
    # 創建一個簡單的地圖（只有空地）
    map_system.map = [[TILE_EMPTY for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
    
    print("📍 放置測試炸彈...")
    
    # 放置多個炸彈，形成連鎖爆炸
    # 炸彈1：中心位置，威力2
    bomb1 = bomb_system.place_bomb(6, 5, 2, 1)  # 中心
    print(f"  炸彈1放置在 (6, 5)，威力2")
    
    # 炸彈2：在炸彈1的爆炸範圍內
    bomb2 = bomb_system.place_bomb(6, 3, 1, 2)  # 上方2格
    print(f"  炸彈2放置在 (6, 3)，威力1")
    
    # 炸彈3：在炸彈1的爆炸範圍內
    bomb3 = bomb_system.place_bomb(8, 5, 1, 1)  # 右方2格
    print(f"  炸彈3放置在 (8, 5)，威力1")
    
    # 炸彈4：在炸彈2的爆炸範圍內（連鎖）
    bomb4 = bomb_system.place_bomb(6, 1, 1, 2)  # 上方4格
    print(f"  炸彈4放置在 (6, 1)，威力1")
    
    # 炸彈5：不在任何爆炸範圍內
    bomb5 = bomb_system.place_bomb(1, 1, 1, 1)  # 角落
    print(f"  炸彈5放置在 (1, 1)，威力1（不應該被引爆）")
    
    print(f"\n📊 初始狀態：{len(bomb_system.bombs)} 個炸彈")
    
    # 手動引爆炸彈1
    print("\n💥 手動引爆炸彈1...")
    bomb1.explode_immediately()
    
    # 模擬幾幀更新
    print("\n🔄 模擬遊戲更新...")
    for frame in range(10):
        bomb_system.update(map_system, powerup_system, audio_system)
        remaining_bombs = len(bomb_system.bombs)
        print(f"  第{frame+1}幀：剩餘 {remaining_bombs} 個炸彈")
        
        if remaining_bombs == 0:
            break
    
    # 檢查結果
    print(f"\n📊 最終結果：{len(bomb_system.bombs)} 個炸彈")
    
    if len(bomb_system.bombs) == 1:
        print("✅ 測試成功！連鎖爆炸正常工作")
        print("   - 炸彈1引爆了炸彈2和炸彈3")
        print("   - 炸彈2引爆了炸彈4")
        print("   - 炸彈5沒有被引爆（正確）")
    else:
        print("❌ 測試失敗！連鎖爆炸功能有問題")
        print(f"   預期剩餘1個炸彈，實際剩餘{len(bomb_system.bombs)}個")
    
    # 檢查爆炸效果
    explosion_count = len(bomb_system.explosions)
    print(f"\n💥 爆炸效果數量：{explosion_count}")
    
    pygame.quit()
    return len(bomb_system.bombs) == 1

def test_chain_explosion_with_walls():
    """測試有牆壁時的連鎖爆炸"""
    print("\n🧪 測試有牆壁時的連鎖爆炸...")
    
    # 初始化pygame
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("炸彈連鎖爆炸測試（有牆壁）")
    
    # 創建系統
    map_system = MapSystem()
    bomb_system = BombSystem()
    powerup_system = PowerUpSystem()
    audio_system = AudioSystem()
    
    # 創建地圖，在炸彈之間放置軟牆
    map_system.map = [[TILE_EMPTY for _ in range(MAP_WIDTH)] for _ in range(MAP_HEIGHT)]
    map_system.map[6][4] = TILE_SOFT_WALL  # 在炸彈1和炸彈2之間放置軟牆
    print("  在 (6, 4) 放置軟牆")
    
    # 放置炸彈
    bomb1 = bomb_system.place_bomb(6, 5, 2, 1)  # 中心，威力2
    bomb2 = bomb_system.place_bomb(6, 3, 1, 2)  # 上方，威力1
    print(f"  炸彈1放置在 (6, 5)，威力2")
    print(f"  炸彈2放置在 (6, 3)，威力1")
    
    print(f"\n📊 初始狀態：{len(bomb_system.bombs)} 個炸彈")
    
    # 手動引爆炸彈1
    print("\n💥 手動引爆炸彈1...")
    bomb1.explode_immediately()
    
    # 模擬更新
    for frame in range(10):
        bomb_system.update(map_system, powerup_system, audio_system)
        remaining_bombs = len(bomb_system.bombs)
        print(f"  第{frame+1}幀：剩餘 {remaining_bombs} 個炸彈")
        
        if remaining_bombs == 0:
            break
    
    # 檢查結果
    print(f"\n📊 最終結果：{len(bomb_system.bombs)} 個炸彈")
    
    if len(bomb_system.bombs) == 0:
        print("✅ 測試成功！軟牆被摧毀，連鎖爆炸正常工作")
    else:
        print("❌ 測試失敗！軟牆阻擋了連鎖爆炸")
    
    pygame.quit()
    return len(bomb_system.bombs) == 0

if __name__ == "__main__":
    print("🎮 炸彈連鎖爆炸功能測試")
    print("=" * 50)
    
    # 測試1：基本連鎖爆炸
    test1_passed = test_chain_explosion()
    
    # 測試2：有牆壁的連鎖爆炸
    test2_passed = test_chain_explosion_with_walls()
    
    print("\n" + "=" * 50)
    print("📋 測試結果總結：")
    print(f"  基本連鎖爆炸：{'✅ 通過' if test1_passed else '❌ 失敗'}")
    print(f"  有牆壁連鎖爆炸：{'✅ 通過' if test2_passed else '❌ 失敗'}")
    
    if test1_passed and test2_passed:
        print("\n🎉 所有測試通過！連鎖爆炸功能正常工作")
    else:
        print("\n⚠️  部分測試失敗，需要檢查代碼")
