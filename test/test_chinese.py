#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
中文顯示測試腳本
"""

import sys
import os

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_chinese_ui():
    """測試中文UI顯示"""
    try:
        import pygame
        from ui_system import UISystem
        import constants
        
        print("🧪 測試中文UI顯示...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("中文顯示測試")
        
        # 創建UI系統
        ui_system = UISystem(screen)
        print("✅ UI系統創建成功")
        
        # 測試主選單
        ui_system.render_menu()
        pygame.display.flip()
        print("✅ 主選單渲染成功")
        
        # 等待3秒
        pygame.time.wait(3000)
        
        # 測試遊戲HUD
        from player_system import PlayerSystem
        player_system = PlayerSystem()
        player_system.add_player(1, 1, 1)
        player_system.add_player(5, 5, 2)
        
        ui_system.render_hud(player_system.players)
        pygame.display.flip()
        print("✅ 遊戲HUD渲染成功")
        
        # 等待3秒
        pygame.time.wait(3000)
        
        pygame.quit()
        print("🎉 中文顯示測試完成！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 中文顯示測試")
    print("=" * 50)
    
    if test_chinese_ui():
        print("\n🎉 中文顯示正常！遊戲可以正常運行")
    else:
        print("\n❌ 中文顯示有問題，請檢查字體設置")

if __name__ == "__main__":
    main()
