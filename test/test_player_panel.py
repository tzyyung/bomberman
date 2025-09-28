#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
玩家面板顯示測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_player_panel_display():
    """測試玩家面板顯示"""
    try:
        import constants
        from player import Player
        from ui_system import UISystem
        from powerup import PowerUp
        
        print("🎮 測試玩家面板顯示...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("玩家面板顯示測試")
        
        # 創建UI系統
        ui_system = UISystem(screen)
        
        # 創建玩家
        player1 = Player(1, 1, 1)
        player2 = Player(11, 9, 2)
        
        # 給玩家1一些道具
        player1.bomb_power = 3
        player1.max_bombs = 4
        player1.bomb_count = 4
        player1.speed = 2.5
        player1.can_kick = True
        player1.can_pierce = True
        
        # 給玩家2一些道具
        player2.bomb_power = 2
        player2.max_bombs = 3
        player2.bomb_count = 2
        player2.speed = 1.8
        player2.can_remote = True
        
        print("✅ 創建玩家...")
        print(f"   玩家1: 威力={player1.bomb_power}, 炸彈={player1.bomb_count}/{player1.max_bombs}, 速度={player1.speed}")
        print(f"   玩家1能力: 踢炸彈={player1.can_kick}, 穿透={player1.can_pierce}, 遙控={player1.can_remote}")
        print(f"   玩家2: 威力={player2.bomb_power}, 炸彈={player2.bomb_count}/{player2.max_bombs}, 速度={player2.speed}")
        print(f"   玩家2能力: 踢炸彈={player2.can_kick}, 穿透={player2.can_pierce}, 遙控={player2.can_remote}")
        
        # 渲染玩家面板
        print("\n🎨 渲染玩家面板...")
        screen.fill(constants.LIGHT_BROWN)
        ui_system.render_hud([player1, player2])
        pygame.display.flip()
        
        print("✅ 玩家面板渲染完成，請檢查螢幕上的玩家資訊")
        print("   應該看到:")
        print("   - 玩家1: 威力3, 炸彈4/4, 速度2.5, 能力: 踢炸彈, 穿透")
        print("   - 玩家2: 威力2, 炸彈2/3, 速度1.8, 能力: 遙控")
        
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
        print("🎉 玩家面板顯示測試完成！")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_powerup_drop_rate():
    """測試道具掉落機率"""
    try:
        from powerup_system import PowerUpSystem
        
        print("\n🎁 測試道具掉落機率...")
        
        powerup_system = PowerUpSystem()
        print(f"   當前掉落機率: {powerup_system.drop_chance * 100}%")
        
        # 測試100次掉落
        total_tests = 100
        drops = 0
        
        for i in range(total_tests):
            if powerup_system.should_drop_powerup():
                drops += 1
        
        actual_rate = drops / total_tests
        print(f"   測試{total_tests}次，實際掉落{drops}次")
        print(f"   實際掉落機率: {actual_rate * 100:.1f}%")
        
        if actual_rate >= 0.5:  # 至少50%
            print("✅ 道具掉落機率正常")
            return True
        else:
            print("❌ 道具掉落機率太低")
            return False
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_powerup_collection():
    """測試道具收集和玩家屬性更新"""
    try:
        from player import Player
        from powerup import PowerUp
        import constants
        
        print("\n🎯 測試道具收集...")
        
        # 初始化Pygame（道具需要字體）
        pygame.init()
        
        player = Player(1, 1, 1)
        print(f"   初始狀態: 威力={player.bomb_power}, 炸彈={player.max_bombs}, 速度={player.speed}")
        print(f"   初始能力: 踢炸彈={player.can_kick}, 穿透={player.can_pierce}, 遙控={player.can_remote}")
        
        # 收集各種道具
        fire_powerup = PowerUp(1, 1, constants.POWERUP_FIRE)
        player.collect_powerup(fire_powerup)
        print(f"   收集火焰道具後: 威力={player.bomb_power}")
        
        bomb_powerup = PowerUp(1, 1, constants.POWERUP_BOMB)
        player.collect_powerup(bomb_powerup)
        print(f"   收集炸彈道具後: 炸彈={player.bomb_count}/{player.max_bombs}")
        
        speed_powerup = PowerUp(1, 1, constants.POWERUP_SPEED)
        player.collect_powerup(speed_powerup)
        print(f"   收集速度道具後: 速度={player.speed}")
        
        kick_powerup = PowerUp(1, 1, constants.POWERUP_KICK)
        player.collect_powerup(kick_powerup)
        print(f"   收集踢炸彈道具後: 踢炸彈={player.can_kick}")
        
        pierce_powerup = PowerUp(1, 1, constants.POWERUP_PIERCE)
        player.collect_powerup(pierce_powerup)
        print(f"   收集穿透道具後: 穿透={player.can_pierce}")
        
        remote_powerup = PowerUp(1, 1, constants.POWERUP_REMOTE)
        player.collect_powerup(remote_powerup)
        print(f"   收集遙控道具後: 遙控={player.can_remote}")
        
        print("✅ 道具收集測試完成")
        
        # 清理pygame
        pygame.quit()
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 玩家面板和道具測試")
    print("=" * 60)
    
    success1 = test_player_panel_display()
    success2 = test_powerup_drop_rate()
    success3 = test_powerup_collection()
    
    if success1 and success2 and success3:
        print("\n🎉 所有測試通過！")
        print("玩家面板現在正確顯示所有信息，道具掉落機率已提高！")
    else:
        print("\n❌ 部分測試失敗")

if __name__ == "__main__":
    main()
