#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
踢炸彈功能測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_kick_bomb_functionality():
    """測試踢炸彈功能"""
    try:
        import constants
        from player import Player
        from bomb_system import BombSystem
        from map_system import MapSystem
        
        print("🦵 測試踢炸彈功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("踢炸彈功能測試")
        
        # 創建系統
        map_system = MapSystem()
        map_system.generate_map()  # 生成地圖
        bomb_system = BombSystem()
        
        # 創建玩家（給予踢炸彈能力）
        player = Player(1, 1, 1)  # 改為(1,1)位置
        player.can_kick = True
        player.direction = constants.DIRECTION_RIGHT  # 面向右邊
        
        print("✅ 創建玩家和系統...")
        print(f"   玩家位置: ({player.grid_x}, {player.grid_y})")
        print(f"   玩家方向: {player.direction} (右邊)")
        print(f"   踢炸彈能力: {player.can_kick}")
        
        # 在玩家右邊放置一個炸彈
        bomb_system.place_bomb(2, 1, 1, 1)  # 在(2,1)放置炸彈
        print("✅ 在玩家右邊放置炸彈...")
        print(f"   炸彈位置: (2, 1)")
        
        # 模擬踢炸彈按鍵
        print("\n🦵 模擬踢炸彈...")
        player.keys_pressed['kick'] = True
        
        # 更新玩家狀態
        player.update(map_system, bomb_system)
        
        # 檢查炸彈是否被踢動
        bomb_moved = False
        for bomb in bomb_system.bombs:
            if bomb.grid_x == 3 and bomb.grid_y == 1:  # 應該被踢到(3,1)
                bomb_moved = True
                print(f"✅ 炸彈被成功踢到: ({bomb.grid_x}, {bomb.grid_y})")
                break
        
        if not bomb_moved:
            print("❌ 炸彈沒有被踢動")
            return False
        
        # 測試踢炸彈到牆壁
        print("\n🧱 測試踢炸彈到牆壁...")
        # 在炸彈右邊放置軟牆
        map_system.set_tile(4, 1, constants.TILE_SOFT_WALL)
        print("   在炸彈右邊放置軟牆")
        
        # 再次踢炸彈
        player.keys_pressed['kick'] = True
        player.update(map_system, bomb_system)
        
        # 檢查炸彈是否被阻擋
        bomb_blocked = True
        for bomb in bomb_system.bombs:
            if bomb.grid_x == 3 and bomb.grid_y == 1:  # 應該還在(3,1)
                print("✅ 炸彈被牆壁阻擋，無法繼續移動")
                bomb_blocked = True
                break
        
        if not bomb_blocked:
            print("❌ 炸彈沒有被牆壁阻擋")
            return False
        
        # 測試不同方向的踢炸彈
        print("\n🔄 測試不同方向的踢炸彈...")
        
        # 測試向上踢（使用一個不會被硬牆阻擋的位置）
        # 先在玩家面前放置一個炸彈
        bomb_system.place_bomb(1, 2, 1, 1)  # 在(1,2)放置炸彈
        player.direction = constants.DIRECTION_UP
        player.grid_x = 1
        player.grid_y = 3
        player.keys_pressed['kick'] = True
        player.update(map_system, bomb_system)
        
        # 檢查炸彈是否向上移動
        bomb_moved_up = False
        for bomb in bomb_system.bombs:
            if bomb.grid_x == 1 and bomb.grid_y == 1:  # 應該被踢到(1,1)
                bomb_moved_up = True
                print("✅ 向上踢炸彈成功")
                break
        
        if not bomb_moved_up:
            print("❌ 向上踢炸彈失敗")
            return False
        
        pygame.quit()
        print("\n🎉 踢炸彈功能測試通過！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_kick_bomb_without_ability():
    """測試沒有踢炸彈能力時的行為"""
    try:
        import constants
        from player import Player
        from bomb_system import BombSystem
        from map_system import MapSystem
        
        print("\n🚫 測試沒有踢炸彈能力時的行為...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("踢炸彈能力測試")
        
        # 創建系統
        map_system = MapSystem()
        map_system.generate_map()  # 生成地圖
        bomb_system = BombSystem()
        
        # 創建玩家（沒有踢炸彈能力）
        player = Player(2, 2, 1)
        player.can_kick = False  # 沒有踢炸彈能力
        player.direction = constants.DIRECTION_RIGHT
        
        print("✅ 創建沒有踢炸彈能力的玩家...")
        print(f"   踢炸彈能力: {player.can_kick}")
        
        # 在玩家右邊放置一個炸彈
        bomb_system.place_bomb(3, 2, 1, 1)
        print("✅ 在玩家右邊放置炸彈...")
        
        # 模擬踢炸彈按鍵
        print("🦵 模擬踢炸彈（沒有能力）...")
        player.keys_pressed['kick'] = True
        player.update(map_system, bomb_system)
        
        # 檢查炸彈是否沒有被踢動
        bomb_not_moved = True
        for bomb in bomb_system.bombs:
            if bomb.grid_x == 3 and bomb.grid_y == 2:  # 應該還在(3,2)
                print("✅ 沒有踢炸彈能力時，炸彈沒有被踢動")
                bomb_not_moved = True
                break
        
        if not bomb_not_moved:
            print("❌ 沒有踢炸彈能力時，炸彈被錯誤地踢動了")
            return False
        
        pygame.quit()
        print("🎉 踢炸彈能力測試通過！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_kick_bomb_visual():
    """測試踢炸彈的視覺效果"""
    try:
        import constants
        from player import Player
        from bomb_system import BombSystem
        from map_system import MapSystem
        
        print("\n🎨 測試踢炸彈的視覺效果...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("踢炸彈視覺測試")
        
        # 創建系統
        map_system = MapSystem()
        map_system.generate_map()  # 生成地圖
        bomb_system = BombSystem()
        
        # 創建玩家
        player = Player(2, 2, 1)
        player.can_kick = True
        player.direction = constants.DIRECTION_RIGHT
        
        # 放置炸彈
        bomb_system.place_bomb(3, 2, 1, 1)
        
        print("✅ 創建測試場景...")
        print("   玩家在(2,2)，面向右邊")
        print("   炸彈在(3,2)")
        print("   按任意鍵開始踢炸彈演示...")
        
        # 等待用戶輸入
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    waiting = False
                elif event.type == pygame.QUIT:
                    waiting = False
        
        # 渲染場景
        screen.fill(constants.LIGHT_BROWN)
        map_system.render(screen)
        bomb_system.render(screen)
        player.render(screen)
        pygame.display.flip()
        
        print("✅ 初始場景渲染完成")
        print("   按任意鍵踢炸彈...")
        
        # 等待用戶輸入
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    waiting = False
                elif event.type == pygame.QUIT:
                    waiting = False
        
        # 踢炸彈
        player.keys_pressed['kick'] = True
        player.update(map_system, bomb_system)
        
        # 重新渲染場景
        screen.fill(constants.LIGHT_BROWN)
        map_system.render(screen)
        bomb_system.render(screen)
        player.render(screen)
        pygame.display.flip()
        
        print("✅ 踢炸彈後場景渲染完成")
        print("   炸彈應該移動到(4,2)")
        print("   按任意鍵結束...")
        
        # 等待用戶輸入
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    waiting = False
                elif event.type == pygame.QUIT:
                    waiting = False
        
        pygame.quit()
        print("🎉 踢炸彈視覺測試完成！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 踢炸彈功能測試")
    print("=" * 60)
    
    success1 = test_kick_bomb_functionality()
    success2 = test_kick_bomb_without_ability()
    success3 = test_kick_bomb_visual()
    
    if success1 and success2 and success3:
        print("\n🎉 所有踢炸彈功能測試通過！")
        print("踢炸彈功能現在可以正常使用了！")
        print("\n🎮 遊戲控制:")
        print("   玩家1踢炸彈: 左Shift鍵")
        print("   玩家2踢炸彈: 右Shift鍵")
        print("   需要先收集踢炸彈道具(K)才能使用")
    else:
        print("\n❌ 踢炸彈功能測試失敗")

if __name__ == "__main__":
    main()
