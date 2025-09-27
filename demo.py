#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
炸彈超人遊戲演示腳本
展示遊戲的基本功能和玩法
"""

import sys
import os
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def demo_game_mechanics():
    """演示遊戲機制"""
    print("🎮 炸彈超人遊戲演示")
    print("=" * 50)
    
    try:
        import pygame
        from constants import *
        from map_system import MapSystem
        from player_system import PlayerSystem
        from bomb_system import BombSystem
        from powerup_system import PowerUpSystem
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("炸彈超人演示")
        clock = pygame.time.Clock()
        
        # 創建遊戲系統
        map_system = MapSystem()
        player_system = PlayerSystem()
        bomb_system = BombSystem()
        powerup_system = PowerUpSystem()
        
        # 初始化遊戲
        map_system.generate_map()
        player_system.add_player(1, 1, 1)
        player_system.add_player(MAP_WIDTH - 2, MAP_HEIGHT - 2, 2)
        
        print("✅ 遊戲系統初始化完成")
        print("✅ 地圖生成完成")
        print("✅ 玩家創建完成")
        
        # 演示道具生成
        powerup_system.spawn_powerup(5, 5)
        powerup_system.spawn_powerup(7, 7)
        print("✅ 道具生成完成")
        
        # 演示炸彈放置
        bomb_system.place_bomb(3, 3, 2, 1)
        bomb_system.place_bomb(9, 9, 1, 2)
        print("✅ 炸彈放置完成")
        
        print("\n🎯 遊戲演示開始...")
        print("按ESC退出演示")
        
        # 演示迴圈
        running = True
        demo_time = 0
        max_demo_time = 10000  # 10秒演示
        
        while running and demo_time < max_demo_time:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    running = False
            
            # 更新遊戲狀態
            player_system.update(map_system, bomb_system)
            bomb_system.update(map_system, powerup_system)
            powerup_system.update()
            
            # 渲染畫面
            screen.fill(BLACK)
            map_system.render(screen)
            powerup_system.render(screen)
            bomb_system.render(screen)
            player_system.render(screen)
            
            # 顯示演示資訊
            font = pygame.font.Font(None, 36)
            demo_text = font.render("炸彈超人演示 - 按ESC退出", True, WHITE)
            screen.blit(demo_text, (10, 10))
            
            pygame.display.flip()
            clock.tick(FPS)
            demo_time += clock.get_time()
        
        pygame.quit()
        print("✅ 演示完成")
        
    except Exception as e:
        print(f"❌ 演示失敗: {e}")
        return False
    
    return True

def main():
    """主函數"""
    print("開始炸彈超人遊戲演示...")
    
    if demo_game_mechanics():
        print("\n🎉 演示成功完成！")
        print("\n遊戲特色展示:")
        print("- ✅ 地圖生成和渲染")
        print("- ✅ 玩家移動和碰撞檢測")
        print("- ✅ 炸彈放置和爆炸系統")
        print("- ✅ 道具生成和收集")
        print("- ✅ 連鎖爆炸效果")
        print("\n運行 'python main.py' 開始完整遊戲！")
    else:
        print("\n❌ 演示失敗，請檢查環境設置")

if __name__ == "__main__":
    main()
