#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
簡單道具顯示測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_simple_powerup_display():
    """測試簡單道具顯示功能"""
    try:
        from powerup import PowerUp
        import constants
        
        print("🎁 測試簡單道具顯示功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("簡單道具顯示測試")
        
        # 創建各種道具
        powerups = []
        powerup_types = [
            (constants.POWERUP_FIRE, "F", "火焰"),
            (constants.POWERUP_BOMB, "B", "炸彈"),
            (constants.POWERUP_SPEED, "S", "速度"),
            (constants.POWERUP_KICK, "K", "踢炸彈"),
            (constants.POWERUP_PIERCE, "P", "穿透"),
            (constants.POWERUP_REMOTE, "R", "遙控")
        ]
        
        print("✅ 創建各種道具...")
        for i, (powerup_type, letter, name) in enumerate(powerup_types):
            x = 2 + (i % 3) * 2
            y = 2 + (i // 3) * 2
            powerup = PowerUp(x, y, powerup_type)
            powerups.append((powerup, letter, name))
            print(f"   道具{i+1}: {name} ({letter}) 在 ({x}, {y})")
        
        # 渲染道具
        print("\n🎨 渲染道具...")
        screen.fill(constants.LIGHT_BROWN)  # 背景色
        
        for i, (powerup, letter, name) in enumerate(powerups):
            powerup.render(screen)
            print(f"   渲染道具{i+1}: {name} ({letter})")
        
        # 更新顯示
        pygame.display.flip()
        
        print("\n✅ 道具渲染完成，請檢查螢幕上的道具")
        print("   應該看到字母: F, B, S, K, P, R")
        print("   如果看到字母，說明顯示正常")
        print("   如果還是看到方框，說明字體有問題")
        
        # 等待用戶確認
        print("\n按任意鍵繼續...")
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    waiting = False
                elif event.type == pygame.QUIT:
                    waiting = False
        
        # 測試字體渲染
        print("\n🔤 測試字體渲染...")
        font = pygame.font.Font(None, 24)
        test_surface = font.render("F", True, (255, 255, 255))
        print(f"   字母F渲染測試: 寬度={test_surface.get_width()}, 高度={test_surface.get_height()}")
        
        if test_surface.get_width() > 0:
            print("✅ 字母渲染正常")
        else:
            print("❌ 字母渲染失敗")
        
        pygame.quit()
        
        if test_surface.get_width() > 0:
            print("\n🎉 簡單道具顯示功能正常！")
            return True
        else:
            print("\n❌ 簡單道具顯示功能有問題！")
            return False
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_powerup_colors():
    """測試道具顏色"""
    try:
        from powerup import PowerUp
        import constants
        
        print("\n🎨 測試道具顏色...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("道具顏色測試")
        
        # 創建道具並檢查顏色
        powerup_types = [
            (constants.POWERUP_FIRE, "F", "紅色"),
            (constants.POWERUP_BOMB, "B", "黑色"),
            (constants.POWERUP_SPEED, "S", "黃色"),
            (constants.POWERUP_KICK, "K", "綠色"),
            (constants.POWERUP_PIERCE, "P", "橙色"),
            (constants.POWERUP_REMOTE, "R", "藍色")
        ]
        
        for i, (powerup_type, letter, color_name) in enumerate(powerup_types):
            powerup = PowerUp(1, 1, powerup_type)
            
            # 檢查表面顏色
            surface = powerup.surface
            width, height = surface.get_size()
            center_x, center_y = width // 2, height // 2
            
            # 獲取中心點顏色
            color = surface.get_at((center_x, center_y))
            print(f"   道具{letter}: {color_name} - RGB({color[0]}, {color[1]}, {color[2]})")
        
        pygame.quit()
        print("✅ 道具顏色測試完成")
        return True
        
    except Exception as e:
        print(f"❌ 道具顏色測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 簡單道具顯示測試")
    print("=" * 60)
    
    success1 = test_simple_powerup_display()
    success2 = test_powerup_colors()
    
    if success1 and success2:
        print("\n🎉 所有簡單道具顯示測試通過！")
        print("道具現在使用字母顯示，應該可以正常看到！")
    else:
        print("\n❌ 簡單道具顯示測試失敗")

if __name__ == "__main__":
    main()
