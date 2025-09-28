#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
測試防護罩功能
驗證防護罩道具是否正常工作
"""

import pygame
import sys
import os
import time

# 添加src目錄到路徑
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

# 先導入pygame
import pygame
pygame.init()

# 導入常量
from src.constants import *

def test_shield_powerup_creation():
    """測試防護罩道具創建"""
    print("🛡️ 測試防護罩道具創建...")
    
    try:
        from src.powerup import PowerUp
        
        # 創建防護罩道具
        shield_powerup = PowerUp(5, 5, POWERUP_SHIELD)
        
        print(f"✅ 防護罩道具創建成功")
        print(f"   類型: {shield_powerup.type}")
        print(f"   位置: ({shield_powerup.grid_x}, {shield_powerup.grid_y})")
        print(f"   像素位置: ({shield_powerup.pixel_x}, {shield_powerup.pixel_y})")
        
        # 檢查道具外觀
        if shield_powerup.type == POWERUP_SHIELD:
            print("✅ 道具類型正確")
        else:
            print("❌ 道具類型錯誤")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False

def test_player_shield_functionality():
    """測試玩家防護罩功能"""
    print("\n🛡️ 測試玩家防護罩功能...")
    
    try:
        from src.player import Player
        from src.powerup import PowerUp
        
        # 創建玩家
        player = Player(5, 5, 1)
        
        print(f"✅ 玩家創建成功")
        print(f"   初始防護罩狀態: {player.has_shield}")
        
        # 創建防護罩道具
        shield_powerup = PowerUp(5, 5, POWERUP_SHIELD)
        
        # 玩家收集防護罩道具
        print("🎁 玩家收集防護罩道具...")
        player.collect_powerup(shield_powerup)
        
        print(f"   收集後防護罩狀態: {player.has_shield}")
        print(f"   防護罩開始時間: {player.shield_start_time}")
        
        if player.has_shield:
            print("✅ 防護罩激活成功")
        else:
            print("❌ 防護罩激活失敗")
            return False
        
        # 測試無敵狀態
        print("🛡️ 測試無敵狀態...")
        is_invulnerable = player.is_invulnerable()
        print(f"   無敵狀態: {is_invulnerable}")
        
        if is_invulnerable:
            print("✅ 無敵狀態正常")
        else:
            print("❌ 無敵狀態異常")
            return False
        
        # 測試死亡保護
        print("💀 測試死亡保護...")
        death_result = player.die()
        print(f"   死亡結果: {death_result}")
        print(f"   玩家存活狀態: {player.alive}")
        
        if not death_result and player.alive:
            print("✅ 防護罩保護正常")
        else:
            print("❌ 防護罩保護失效")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False

def test_shield_duration():
    """測試防護罩持續時間"""
    print("\n⏰ 測試防護罩持續時間...")
    
    try:
        from src.player import Player
        from src.powerup import PowerUp
        
        # 創建玩家
        player = Player(5, 5, 1)
        
        # 創建防護罩道具
        shield_powerup = PowerUp(5, 5, POWERUP_SHIELD)
        
        # 玩家收集防護罩道具
        player.collect_powerup(shield_powerup)
        
        print(f"✅ 防護罩激活，持續時間: {player.shield_duration}毫秒")
        
        # 模擬時間流逝（加速測試）
        print("⏳ 模擬時間流逝...")
        
        # 模擬5秒後
        player.shield_start_time -= 5000  # 減少5秒
        player.update_shield()
        print(f"   5秒後防護罩狀態: {player.has_shield}")
        
        # 模擬10秒後
        player.shield_start_time -= 5000  # 再減少5秒
        player.update_shield()
        print(f"   10秒後防護罩狀態: {player.has_shield}")
        
        if not player.has_shield:
            print("✅ 防護罩時間到期正常失效")
        else:
            print("❌ 防護罩時間到期未失效")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False

if __name__ == "__main__":
    print("🎮 防護罩功能測試")
    print("=" * 50)
    
    # 測試1：防護罩道具創建
    test1_passed = test_shield_powerup_creation()
    
    # 測試2：玩家防護罩功能
    test2_passed = test_player_shield_functionality()
    
    # 測試3：防護罩持續時間
    test3_passed = test_shield_duration()
    
    print("\n" + "=" * 50)
    print("📋 測試結果總結：")
    print(f"  防護罩道具創建：{'✅ 通過' if test1_passed else '❌ 失敗'}")
    print(f"  玩家防護罩功能：{'✅ 通過' if test2_passed else '❌ 失敗'}")
    print(f"  防護罩持續時間：{'✅ 通過' if test3_passed else '❌ 失敗'}")
    
    if test1_passed and test2_passed and test3_passed:
        print("\n🎉 所有測試通過！防護罩功能正常工作")
    else:
        print("\n⚠️  部分測試失敗，需要檢查代碼")
    
    pygame.quit()
