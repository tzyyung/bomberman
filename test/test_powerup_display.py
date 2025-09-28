#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
道具顯示測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_powerup_display():
    """測試道具顯示功能"""
    try:
        from powerup import PowerUp
        import constants
        
        print("🎁 測試道具顯示功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("道具顯示測試")
        
        # 創建各種道具
        powerups = []
        powerup_types = [
            (constants.POWERUP_FIRE, "火焰"),
            (constants.POWERUP_BOMB, "炸彈"),
            (constants.POWERUP_SPEED, "速度"),
            (constants.POWERUP_KICK, "踢炸彈"),
            (constants.POWERUP_PIERCE, "穿透"),
            (constants.POWERUP_REMOTE, "遙控")
        ]
        
        print("✅ 創建各種道具...")
        for i, (powerup_type, name) in enumerate(powerup_types):
            x = 2 + (i % 3) * 2
            y = 2 + (i // 3) * 2
            powerup = PowerUp(x, y, powerup_type)
            powerups.append(powerup)
            print(f"   道具{i+1}: {name} 在 ({x}, {y})")
        
        # 渲染道具
        print("\n🎨 渲染道具...")
        screen.fill(constants.LIGHT_BROWN)  # 背景色
        
        for i, powerup in enumerate(powerups):
            powerup.render(screen)
            print(f"   渲染道具{i+1}: {['火焰', '炸彈', '速度', '踢炸彈', '穿透', '遙控'][i]}")
        
        # 更新顯示
        pygame.display.flip()
        
        print("\n✅ 道具渲染完成，請檢查螢幕上的道具圖示")
        print("   如果看到emoji圖示（🔥💣⚡👟🕳️📱），說明顯示正常")
        print("   如果看到方塊或亂碼，說明字體有問題")
        
        # 等待用戶確認
        print("\n按任意鍵繼續...")
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    waiting = False
                elif event.type == pygame.QUIT:
                    waiting = False
        
        # 測試字體載入
        print("\n🔤 測試字體載入...")
        test_powerup = PowerUp(1, 1, constants.POWERUP_FIRE)
        font = test_powerup._load_chinese_font(20)
        print(f"   載入的字體: {font}")
        
        # 測試emoji渲染
        print("\n🔥 測試emoji渲染...")
        test_surface = font.render("🔥", True, (255, 255, 255))
        print(f"   emoji渲染測試: 寬度={test_surface.get_width()}, 高度={test_surface.get_height()}")
        
        if test_surface.get_width() > 0:
            print("✅ emoji渲染正常")
        else:
            print("❌ emoji渲染失敗")
        
        pygame.quit()
        
        if test_surface.get_width() > 0:
            print("\n🎉 道具顯示功能正常！")
            return True
        else:
            print("\n❌ 道具顯示功能有問題！")
            return False
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_powerup_in_game():
    """測試遊戲中的道具顯示"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("\n🎮 測試遊戲中的道具顯示...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("遊戲道具顯示測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 手動生成一些道具
        powerup_system = game_engine.powerup_system
        powerup_system.spawn_powerup(5, 5)  # 火焰
        powerup_system.spawn_powerup(6, 6)  # 炸彈
        powerup_system.spawn_powerup(7, 7)  # 速度
        
        print(f"✅ 生成道具數量: {len(powerup_system.powerups)}")
        
        # 渲染遊戲
        print("🎨 渲染遊戲畫面...")
        game_engine.render()
        
        print("✅ 遊戲渲染完成，請檢查螢幕上的道具")
        print("   道具應該顯示在遊戲地圖上，帶有emoji圖示")
        
        # 等待用戶確認
        print("\n按任意鍵繼續...")
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    waiting = False
                elif event.type == pygame.QUIT:
                    waiting = False
        
        pygame.quit()
        print("✅ 遊戲道具顯示測試完成")
        return True
        
    except Exception as e:
        print(f"❌ 遊戲道具顯示測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 道具顯示測試")
    print("=" * 60)
    
    success1 = test_powerup_display()
    success2 = test_powerup_in_game()
    
    if success1 and success2:
        print("\n🎉 所有道具顯示測試通過！")
        print("道具名稱現在可以正確顯示了！")
    else:
        print("\n❌ 道具顯示測試失敗")

if __name__ == "__main__":
    main()
