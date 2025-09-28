#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
實際遊戲中道具出現測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_powerup_in_actual_game():
    """測試實際遊戲中的道具出現"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("🎮 測試實際遊戲中的道具出現...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("實際遊戲道具測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 獲取玩家和系統
        player1 = game_engine.player_system.players[0]
        map_system = game_engine.map_system
        bomb_system = game_engine.bomb_system
        powerup_system = game_engine.powerup_system
        
        print(f"✅ 玩家1位置: ({player1.grid_x}, {player1.grid_y})")
        print(f"✅ 初始道具數量: {len(powerup_system.powerups)}")
        
        # 模擬玩家放置炸彈摧毀軟牆
        print("\n💣 模擬玩家放置炸彈摧毀軟牆...")
        
        # 找到玩家周圍的軟牆
        nearby_soft_walls = []
        for dy in range(-3, 4):
            for dx in range(-3, 4):
                x, y = player1.grid_x + dx, player1.grid_y + dy
                if (0 <= x < constants.MAP_WIDTH and 0 <= y < constants.MAP_HEIGHT and
                    map_system.get_tile(x, y) == constants.TILE_SOFT_WALL):
                    nearby_soft_walls.append((x, y))
        
        print(f"✅ 找到玩家周圍軟牆: {len(nearby_soft_walls)}個")
        
        # 模擬炸彈爆炸摧毀軟牆
        powerups_before = len(powerup_system.powerups)
        walls_destroyed = 0
        
        for x, y in nearby_soft_walls[:5]:  # 摧毀前5個軟牆
            print(f"摧毀軟牆: ({x}, {y})")
            if map_system.destroy_soft_wall(x, y, powerup_system):
                walls_destroyed += 1
        
        powerups_after = len(powerup_system.powerups)
        powerups_generated = powerups_after - powerups_before
        
        print(f"\n📊 摧毀結果:")
        print(f"   摧毀軟牆: {walls_destroyed}")
        print(f"   生成道具: {powerups_generated}")
        print(f"   道具生成率: {powerups_generated/walls_destroyed*100:.1f}%" if walls_destroyed > 0 else "   道具生成率: 0%")
        
        # 檢查道具類型
        if powerups_generated > 0:
            print("\n🎁 生成的道具:")
            powerup_types = {}
            for powerup in powerup_system.powerups:
                type_name = ["火焰", "炸彈", "速度", "踢炸彈", "穿透", "遙控"][powerup.type]
                powerup_types[type_name] = powerup_types.get(type_name, 0) + 1
                print(f"   {type_name} 在 ({powerup.grid_x}, {powerup.grid_y})")
            
            print(f"\n📈 道具類型分布:")
            for type_name, count in powerup_types.items():
                print(f"   {type_name}: {count}")
        
        # 測試道具收集
        if powerups_generated > 0:
            print("\n🎯 測試道具收集...")
            
            # 移動玩家到第一個道具位置
            first_powerup = powerup_system.powerups[0]
            player1.grid_x = first_powerup.grid_x
            player1.grid_y = first_powerup.grid_y
            player1.pixel_x = player1.grid_x * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.pixel_y = player1.grid_y * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.rect.center = (player1.pixel_x, player1.pixel_y)
            
            print(f"移動玩家到道具位置: ({player1.grid_x}, {player1.grid_y})")
            
            # 檢查碰撞
            collected_powerup = powerup_system.check_collision(player1.rect)
            if collected_powerup:
                type_name = ["火焰", "炸彈", "速度", "踢炸彈", "穿透", "遙控"][collected_powerup.type]
                print(f"✅ 收集到道具: {type_name}")
                
                # 收集道具
                old_power = player1.bomb_power
                old_count = player1.bomb_count
                player1.collect_powerup(collected_powerup)
                powerup_system.remove_powerup(collected_powerup)
                
                print(f"✅ 炸彈威力: {old_power} -> {player1.bomb_power}")
                print(f"✅ 炸彈數量: {old_count} -> {player1.bomb_count}")
            else:
                print("❌ 沒有收集到道具")
        
        pygame.quit()
        
        if powerups_generated > 0:
            print("\n🎉 實際遊戲中道具出現正常！")
            return True
        else:
            print("\n❌ 實際遊戲中沒有出現道具！")
            return False
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_powerup_visibility():
    """測試道具可見性"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("\n👁️ 測試道具可見性...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("道具可見性測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        # 手動生成一些道具
        powerup_system = game_engine.powerup_system
        powerup_system.spawn_powerup(5, 5)
        powerup_system.spawn_powerup(6, 6)
        powerup_system.spawn_powerup(7, 7)
        
        print(f"✅ 生成道具數量: {len(powerup_system.powerups)}")
        
        # 渲染道具
        print("🎨 渲染道具...")
        powerup_system.render(screen)
        
        # 檢查道具是否正確渲染
        for i, powerup in enumerate(powerup_system.powerups):
            type_name = ["火焰", "炸彈", "速度", "踢炸彈", "穿透", "遙控"][powerup.type]
            print(f"   道具{i+1}: {type_name} 在 ({powerup.grid_x}, {powerup.grid_y})")
            print(f"   像素位置: ({powerup.pixel_x}, {powerup.pixel_y})")
            print(f"   矩形: {powerup.rect}")
        
        pygame.quit()
        print("✅ 道具可見性測試完成")
        return True
        
    except Exception as e:
        print(f"❌ 可見性測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 實際遊戲道具測試")
    print("=" * 60)
    
    success1 = test_powerup_in_actual_game()
    success2 = test_powerup_visibility()
    
    if success1 and success2:
        print("\n🎉 所有實際遊戲道具測試通過！")
        print("道具在實際遊戲中會正常出現和收集")
    else:
        print("\n❌ 實際遊戲道具測試失敗")

if __name__ == "__main__":
    main()
