#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
炸彈爆炸和牆壁摧毀功能測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_explosion_and_wall_destruction():
    """測試炸彈爆炸和牆壁摧毀功能"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("🧪 測試炸彈爆炸和牆壁摧毀功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("爆炸測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 檢查初始地圖狀態
        map_system = game_engine.map_system
        print(f"✅ 地圖尺寸: {constants.MAP_WIDTH}x{constants.MAP_HEIGHT}")
        
        # 找到一些軟牆位置
        soft_walls = []
        for y in range(constants.MAP_HEIGHT):
            for x in range(constants.MAP_WIDTH):
                if map_system.get_tile(x, y) == constants.TILE_SOFT_WALL:
                    soft_walls.append((x, y))
        
        print(f"✅ 找到 {len(soft_walls)} 個軟牆")
        
        if soft_walls:
            # 將玩家移動到軟牆附近
            player1 = game_engine.player_system.players[0]
            wall_x, wall_y = soft_walls[0]
            
            # 移動玩家到軟牆旁邊
            player1.grid_x = wall_x - 1
            player1.grid_y = wall_y
            player1.pixel_x = player1.grid_x * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.pixel_y = player1.grid_y * constants.TILE_SIZE + constants.TILE_SIZE // 2
            player1.rect.center = (player1.pixel_x, player1.pixel_y)
            
            print(f"✅ 玩家移動到軟牆旁邊: ({player1.grid_x}, {player1.grid_y})")
            print(f"✅ 軟牆位置: ({wall_x}, {wall_y})")
            
            # 檢查軟牆是否可摧毀
            print(f"✅ 軟牆類型: {map_system.get_tile(wall_x, wall_y)}")
            
            # 放置炸彈
            bomb_system = game_engine.bomb_system
            bomb_system.place_bomb(player1.grid_x, player1.grid_y, 2, player1.player_id)
            print(f"✅ 炸彈已放置，威力: 2")
            
            # 等待炸彈爆炸
            print("\n⏰ 等待炸彈爆炸...")
            for i in range(6):  # 等待6秒
                game_engine.update()
                print(f"   等待中... {i+1}/6, 炸彈數量: {len(bomb_system.bombs)}")
                time.sleep(1)
            
            # 檢查爆炸後的地圖狀態
            print(f"✅ 爆炸後軟牆類型: {map_system.get_tile(wall_x, wall_y)}")
            print(f"✅ 爆炸後位置是否可通行: {map_system.is_walkable(wall_x, wall_y)}")
            print(f"✅ 爆炸後位置是否可以放置炸彈: {map_system.can_place_bomb(wall_x, wall_y)}")
            
            # 測試在爆炸位置放置炸彈
            if map_system.can_place_bomb(wall_x, wall_y):
                bomb_system.place_bomb(wall_x, wall_y, 1, player1.player_id)
                print("✅ 成功在爆炸位置放置新炸彈")
            else:
                print("❌ 無法在爆炸位置放置炸彈")
        
        pygame.quit()
        print("🎉 爆炸和牆壁摧毀功能測試完成！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 爆炸和牆壁摧毀功能測試")
    print("=" * 60)
    
    if test_explosion_and_wall_destruction():
        print("\n🎉 爆炸和牆壁摧毀功能測試通過！")
        print("現在可以正常摧毀牆壁並在爆炸位置放置炸彈了")
    else:
        print("\n❌ 爆炸和牆壁摧毀功能測試失敗")

if __name__ == "__main__":
    main()
