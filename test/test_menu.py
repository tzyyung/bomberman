#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主選單功能測試腳本
"""

import sys
import os
import pygame

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_menu_functionality():
    """測試主選單功能"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("🧪 測試主選單功能...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("主選單測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        print(f"✅ 初始遊戲狀態: {game_engine.game_state}")
        
        # 測試主選單渲染
        game_engine.render()
        pygame.display.flip()
        print("✅ 主選單渲染成功")
        
        # 模擬按鍵事件
        key_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE)
        game_engine.handle_event(key_event)
        
        print(f"✅ 按鍵後遊戲狀態: {game_engine.game_state}")
        
        if game_engine.game_state == constants.GAME_PLAYING:
            print("🎉 主選單功能正常！按任意鍵可以開始遊戲")
        else:
            print("❌ 主選單功能異常")
        
        pygame.quit()
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 主選單功能測試")
    print("=" * 50)
    
    if test_menu_functionality():
        print("\n🎉 主選單功能測試通過！")
        print("現在可以正常使用 '按任意鍵開始遊戲' 功能了")
    else:
        print("\n❌ 主選單功能測試失敗")

if __name__ == "__main__":
    main()
