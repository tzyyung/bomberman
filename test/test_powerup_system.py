#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
道具系統測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_powerup_drop_rate():
    """測試道具掉落機率"""
    try:
        from powerup_system import PowerUpSystem
        import constants
        
        print("🧪 測試道具掉落機率...")
        
        # 初始化Pygame
        pygame.init()
        
        # 創建道具系統
        powerup_system = PowerUpSystem()
        
        print(f"✅ 道具系統創建成功，掉落機率: {powerup_system.drop_chance * 100}%")
        
        # 測試1000次掉落機率
        print("\n🎲 測試1000次掉落機率...")
        drop_count = 0
        total_tests = 1000
        
        for i in range(total_tests):
            if powerup_system.should_drop_powerup():
                drop_count += 1
        
        actual_rate = drop_count / total_tests
        print(f"✅ 實際掉落機率: {actual_rate * 100:.1f}%")
        print(f"✅ 掉落次數: {drop_count}/{total_tests}")
        
        # 測試道具生成
        print("\n🎁 測試道具生成...")
        powerup_system.spawn_powerup(5, 5)
        powerup_system.spawn_powerup(6, 6)
        powerup_system.spawn_powerup(7, 7)
        
        print(f"✅ 生成道具數量: {len(powerup_system.powerups)}")
        
        # 檢查道具類型
        powerup_types = {}
        for powerup in powerup_system.powerups:
            type_name = ["火焰", "炸彈", "速度", "踢炸彈", "穿透", "遙控"][powerup.type]
            powerup_types[type_name] = powerup_types.get(type_name, 0) + 1
        
        print("✅ 道具類型分布:")
        for type_name, count in powerup_types.items():
            print(f"   {type_name}: {count}")
        
        pygame.quit()
        
        if 0.25 <= actual_rate <= 0.35:  # 允許一些誤差
            print("🎉 道具掉落機率正常！")
            return True
        else:
            print("❌ 道具掉落機率異常！")
            return False
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_powerup_in_game():
    """測試遊戲中的道具生成"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("\n🎮 測試遊戲中的道具生成...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("道具生成測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 檢查初始道具數量
        initial_powerups = len(game_engine.powerup_system.powerups)
        print(f"✅ 初始道具數量: {initial_powerups}")
        
        # 模擬摧毀軟牆來生成道具
        print("\n💥 模擬摧毀軟牆生成道具...")
        
        # 找到地圖上的軟牆
        soft_walls = []
        for y in range(constants.MAP_HEIGHT):
            for x in range(constants.MAP_WIDTH):
                if game_engine.map_system.get_tile(x, y) == constants.TILE_SOFT_WALL:
                    soft_walls.append((x, y))
        
        print(f"✅ 找到軟牆數量: {len(soft_walls)}")
        
        # 摧毀前10個軟牆
        destroyed_walls = 0
        powerups_generated = 0
        
        for i, (x, y) in enumerate(soft_walls[:10]):
            print(f"摧毀軟牆 {i+1}/10: ({x}, {y})")
            
            # 摧毀軟牆
            game_engine.map_system.destroy_soft_wall(x, y, game_engine.powerup_system)
            
            # 檢查是否生成了道具
            current_powerups = len(game_engine.powerup_system.powerups)
            if current_powerups > powerups_generated:
                powerups_generated = current_powerups
                print(f"   ✅ 生成了道具！總數: {powerups_generated}")
            
            destroyed_walls += 1
        
        print(f"\n📊 摧毀結果:")
        print(f"   摧毀軟牆: {destroyed_walls}")
        print(f"   生成道具: {powerups_generated}")
        print(f"   道具生成率: {powerups_generated/destroyed_walls*100:.1f}%")
        
        # 檢查道具位置
        print("\n📍 道具位置:")
        for i, powerup in enumerate(game_engine.powerup_system.powerups):
            type_name = ["火焰", "炸彈", "速度", "踢炸彈", "穿透", "遙控"][powerup.type]
            print(f"   道具{i+1}: {type_name} 在 ({powerup.grid_x}, {powerup.grid_y})")
        
        pygame.quit()
        
        if powerups_generated > 0:
            print("🎉 遊戲中道具生成正常！")
            return True
        else:
            print("❌ 遊戲中沒有生成道具！")
            return False
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_powerup_collection():
    """測試道具收集"""
    try:
        from game_engine import GameEngine
        from player import Player
        import constants
        
        print("\n🎯 測試道具收集...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("道具收集測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        # 手動生成一些道具
        game_engine.powerup_system.spawn_powerup(5, 5)
        game_engine.powerup_system.spawn_powerup(6, 6)
        game_engine.powerup_system.spawn_powerup(7, 7)
        
        print(f"✅ 手動生成道具數量: {len(game_engine.powerup_system.powerups)}")
        
        # 獲取玩家
        player1 = game_engine.player_system.players[0]
        print(f"✅ 玩家1初始位置: ({player1.grid_x}, {player1.grid_y})")
        print(f"   玩家1初始炸彈威力: {player1.bomb_power}")
        print(f"   玩家1初始炸彈數量: {player1.bomb_count}")
        
        # 移動玩家到道具位置並收集
        for i, powerup in enumerate(game_engine.powerup_system.powerups[:]):
            print(f"\n收集道具{i+1}: {['火焰', '炸彈', '速度', '踢炸彈', '穿透', '遙控'][powerup.type]}")
            
            # 移動玩家到道具位置
            player1.grid_x = powerup.grid_x
            player1.grid_y = powerup.grid_y
            player1.pixel_x = player1.grid_x * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.pixel_y = player1.grid_y * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.rect.center = (player1.pixel_x, player1.pixel_y)
            
            # 檢查碰撞
            collected_powerup = game_engine.powerup_system.check_collision(player1.rect)
            if collected_powerup:
                print(f"   ✅ 收集到道具: {['火焰', '炸彈', '速度', '踢炸彈', '穿透', '遙控'][collected_powerup.type]}")
                player1.collect_powerup(collected_powerup)
                game_engine.powerup_system.remove_powerup(collected_powerup)
                print(f"   ✅ 玩家1炸彈威力: {player1.bomb_power}")
                print(f"   ✅ 玩家1炸彈數量: {player1.bomb_count}")
            else:
                print(f"   ❌ 沒有收集到道具")
        
        print(f"\n📊 收集結果:")
        print(f"   剩餘道具: {len(game_engine.powerup_system.powerups)}")
        print(f"   玩家1炸彈威力: {player1.bomb_power}")
        print(f"   玩家1炸彈數量: {player1.bomb_count}")
        
        pygame.quit()
        
        if len(game_engine.powerup_system.powerups) == 0:
            print("🎉 道具收集功能正常！")
            return True
        else:
            print("❌ 道具收集功能有問題！")
            return False
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 道具系統測試")
    print("=" * 60)
    
    success1 = test_powerup_drop_rate()
    success2 = test_powerup_in_game()
    success3 = test_powerup_collection()
    
    if success1 and success2 and success3:
        print("\n🎉 所有道具系統測試通過！")
        print("道具系統完全正常，道具會正常生成和收集")
    else:
        print("\n❌ 道具系統測試失敗")

if __name__ == "__main__":
    main()
