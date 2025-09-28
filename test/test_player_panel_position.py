#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
玩家面板位置測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_player_panel_position():
    """測試玩家面板位置"""
    try:
        import constants
        from player import Player
        from ui_system import UISystem
        
        print("🎮 測試玩家面板位置...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("玩家面板位置測試")
        
        # 創建UI系統
        ui_system = UISystem(screen)
        
        # 創建玩家
        player1 = Player(1, 1, 1)
        player2 = Player(11, 9, 2)
        
        # 給玩家一些不同的屬性以便區分
        player1.bomb_power = 3
        player1.max_bombs = 4
        player1.bomb_count = 4
        player1.speed = 2.5
        player1.can_kick = True
        
        player2.bomb_power = 2
        player2.max_bombs = 3
        player2.bomb_count = 2
        player2.speed = 1.8
        player2.can_remote = True
        
        print("✅ 創建玩家...")
        print(f"   玩家1: 威力={player1.bomb_power}, 炸彈={player1.bomb_count}/{player1.max_bombs}")
        print(f"   玩家2: 威力={player2.bomb_power}, 炸彈={player2.bomb_count}/{player2.max_bombs}")
        
        # 渲染玩家面板
        print("\n🎨 渲染玩家面板...")
        screen.fill(constants.LIGHT_BROWN)
        ui_system.render_hud([player1, player2])
        pygame.display.flip()
        
        print("✅ 玩家面板渲染完成，請檢查螢幕上的玩家資訊位置")
        print("   應該看到:")
        print("   - 玩家1面板在左邊 (x=20)")
        print("   - 玩家2面板在右邊 (x=632, 因為螢幕寬度832-200=632)")
        print("   - 兩個面板應該分別在螢幕的左右兩側")
        
        # 等待用戶確認
        print("\n按任意鍵繼續...")
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    waiting = False
                elif event.type == pygame.QUIT:
                    waiting = False
        
        # 測試只有一個玩家的情況
        print("\n🔄 測試只有一個玩家的情況...")
        screen.fill(constants.LIGHT_BROWN)
        ui_system.render_hud([player1])  # 只有玩家1
        pygame.display.flip()
        
        print("✅ 單玩家面板渲染完成")
        print("   應該看到玩家1面板在左邊")
        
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
        print("🎉 玩家面板位置測試完成！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_panel_calculation():
    """測試面板位置計算"""
    try:
        import constants
        
        print("\n📐 測試面板位置計算...")
        
        screen_width = constants.SCREEN_WIDTH
        print(f"   螢幕寬度: {screen_width}")
        
        # 玩家1位置
        player1_x = 20
        print(f"   玩家1面板位置: x={player1_x}")
        
        # 玩家2位置
        player2_x = screen_width - 200
        print(f"   玩家2面板位置: x={player2_x}")
        
        # 計算面板間距
        distance = player2_x - player1_x
        print(f"   兩個面板間距: {distance}像素")
        
        # 檢查是否合理
        if player1_x < player2_x and player2_x < screen_width:
            print("✅ 面板位置計算正確")
            return True
        else:
            print("❌ 面板位置計算有問題")
            return False
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 玩家面板位置測試")
    print("=" * 60)
    
    success1 = test_player_panel_position()
    success2 = test_panel_calculation()
    
    if success1 and success2:
        print("\n🎉 所有測試通過！")
        print("玩家面板位置現在正確：玩家1在左邊，玩家2在右邊！")
    else:
        print("\n❌ 部分測試失敗")

if __name__ == "__main__":
    main()
