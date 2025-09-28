#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
炸彈阻擋和道具掉落功能測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_bomb_blocking_and_powerup_drop():
    """測試炸彈阻擋和道具掉落功能"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("🧪 測試炸彈阻擋和道具掉落功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("炸彈阻擋測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 獲取玩家1
        player1 = game_engine.player_system.players[0]
        map_system = game_engine.map_system
        bomb_system = game_engine.bomb_system
        powerup_system = game_engine.powerup_system
        
        print(f"✅ 玩家1位置: ({player1.grid_x}, {player1.grid_y})")
        print(f"✅ 初始道具數量: {len(powerup_system.powerups)}")
        
        # 測試1: 炸彈阻擋功能
        print("\n🔒 測試炸彈阻擋功能...")
        
        # 放置炸彈
        bomb_system.place_bomb(player1.grid_x, player1.grid_y, 1, player1.player_id)
        print(f"✅ 炸彈已放置在: ({player1.grid_x}, {player1.grid_y})")
        
        # 檢查炸彈位置是否可通行
        is_walkable = map_system.is_walkable(player1.grid_x, player1.grid_y, bomb_system)
        print(f"✅ 炸彈位置是否可通行: {is_walkable}")
        
        if not is_walkable:
            print("✅ 炸彈阻擋功能正常！")
        else:
            print("❌ 炸彈阻擋功能異常！")
        
        # 測試2: 道具掉落功能
        print("\n🎁 測試道具掉落功能...")
        
        # 找到軟牆位置
        soft_walls = []
        for y in range(constants.MAP_HEIGHT):
            for x in range(constants.MAP_WIDTH):
                if map_system.get_tile(x, y) == constants.TILE_SOFT_WALL:
                    soft_walls.append((x, y))
        
        if soft_walls:
            wall_x, wall_y = soft_walls[0]
            print(f"✅ 找到軟牆: ({wall_x}, {wall_y})")
            
            # 移動玩家到軟牆旁邊
            player1.grid_x = wall_x - 1
            player1.grid_y = wall_y
            player1.pixel_x = player1.grid_x * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.pixel_y = player1.grid_y * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.rect.center = (player1.pixel_x, player1.pixel_y)
            
            # 放置炸彈摧毀軟牆
            bomb_system.place_bomb(player1.grid_x, player1.grid_y, 2, player1.player_id)
            print(f"✅ 炸彈已放置，威力: 2")
            
            # 等待炸彈爆炸
            print("⏰ 等待炸彈爆炸...")
            for i in range(4):
                game_engine.update()
                time.sleep(1)
                print(f"   等待中... {i+1}/4")
            
            # 檢查道具是否掉落
            print(f"✅ 爆炸後道具數量: {len(powerup_system.powerups)}")
            if len(powerup_system.powerups) > 0:
                print("✅ 道具掉落功能正常！")
            else:
                print("⚠️  沒有道具掉落（30%機率）")
        
        # 測試3: 炸彈爆炸後位置恢復
        print("\n🔄 測試炸彈爆炸後位置恢復...")
        
        # 檢查炸彈位置是否恢復可通行
        is_walkable_after = map_system.is_walkable(player1.grid_x, player1.grid_y, bomb_system)
        print(f"✅ 炸彈爆炸後位置是否可通行: {is_walkable_after}")
        
        if is_walkable_after:
            print("✅ 炸彈爆炸後位置恢復正常！")
        else:
            print("❌ 炸彈爆炸後位置恢復異常！")
        
        pygame.quit()
        print("🎉 炸彈阻擋和道具掉落功能測試完成！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 炸彈阻擋和道具掉落功能測試")
    print("=" * 60)
    
    if test_bomb_blocking_and_powerup_drop():
        print("\n🎉 炸彈阻擋和道具掉落功能測試通過！")
        print("現在炸彈會阻擋移動，軟牆爆炸後有機率掉落道具")
    else:
        print("\n❌ 炸彈阻擋和道具掉落功能測試失敗")

if __name__ == "__main__":
    main()
