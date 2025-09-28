#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
測試防護罩視覺效果
驗證防護罩圓形是否正確顯示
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

def test_shield_visual_rendering():
    """測試防護罩視覺渲染"""
    print("🛡️ 測試防護罩視覺渲染...")
    
    try:
        from src.player import Player
        from src.powerup import PowerUp
        
        # 創建螢幕
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("防護罩視覺效果測試")
        
        # 創建玩家
        player = Player(5, 5, 1)
        
        # 創建防護罩道具
        shield_powerup = PowerUp(5, 5, POWERUP_SHIELD)
        
        # 玩家收集防護罩道具
        player.collect_powerup(shield_powerup)
        
        print(f"✅ 玩家防護罩狀態: {player.has_shield}")
        
        # 測試渲染
        clock = pygame.time.Clock()
        running = True
        frame_count = 0
        
        print("🎮 開始視覺效果測試（按ESC退出）...")
        
        while running and frame_count < 300:  # 測試5秒（60fps）
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    running = False
            
            # 清空螢幕
            screen.fill(BLACK)
            
            # 渲染玩家（包含防護罩效果）
            player.render(screen)
            
            # 顯示測試信息
            font = pygame.font.Font(None, 36)
            info_text = font.render("防護罩視覺效果測試", True, WHITE)
            screen.blit(info_text, (10, 10))
            
            if player.has_shield:
                shield_text = font.render("🛡️ 防護罩激活中", True, PURPLE)
                screen.blit(shield_text, (10, 50))
            else:
                no_shield_text = font.render("❌ 無防護罩", True, RED)
                screen.blit(no_shield_text, (10, 50))
            
            # 更新顯示
            pygame.display.flip()
            clock.tick(60)
            frame_count += 1
            
            # 更新防護罩狀態
            player.update_shield()
        
        print("✅ 視覺效果測試完成")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False
    finally:
        pygame.quit()

def test_shield_animation():
    """測試防護罩動畫效果"""
    print("\n🎬 測試防護罩動畫效果...")
    
    try:
        from src.player import Player
        from src.powerup import PowerUp
        
        # 創建螢幕
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("防護罩動畫測試")
        
        # 創建玩家
        player = Player(5, 5, 1)
        
        # 創建防護罩道具
        shield_powerup = PowerUp(5, 5, POWERUP_SHIELD)
        
        # 玩家收集防護罩道具
        player.collect_powerup(shield_powerup)
        
        print("🎬 開始動畫測試...")
        
        # 測試動畫效果
        clock = pygame.time.Clock()
        running = True
        frame_count = 0
        
        while running and frame_count < 600:  # 測試10秒
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    running = False
            
            # 清空螢幕
            screen.fill(BLACK)
            
            # 渲染玩家（包含防護罩動畫）
            player.render(screen)
            
            # 顯示動畫信息
            font = pygame.font.Font(None, 36)
            anim_text = font.render(f"動畫幀: {frame_count}", True, WHITE)
            screen.blit(anim_text, (10, 10))
            
            if player.has_shield:
                # 計算剩餘時間
                current_time = time.time() * 1000
                remaining_time = max(0, player.shield_duration - (current_time - player.shield_start_time))
                time_text = font.render(f"剩餘時間: {remaining_time/1000:.1f}秒", True, PURPLE)
                screen.blit(time_text, (10, 50))
            else:
                expired_text = font.render("防護罩已失效", True, RED)
                screen.blit(expired_text, (10, 50))
            
            # 更新顯示
            pygame.display.flip()
            clock.tick(60)
            frame_count += 1
            
            # 更新防護罩狀態
            player.update_shield()
        
        print("✅ 動畫效果測試完成")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False
    finally:
        pygame.quit()

if __name__ == "__main__":
    print("🎮 防護罩視覺效果測試")
    print("=" * 50)
    
    # 測試1：基本視覺渲染
    test1_passed = test_shield_visual_rendering()
    
    # 測試2：動畫效果
    test2_passed = test_shield_animation()
    
    print("\n" + "=" * 50)
    print("📋 測試結果總結：")
    print(f"  基本視覺渲染：{'✅ 通過' if test1_passed else '❌ 失敗'}")
    print(f"  動畫效果：{'✅ 通過' if test2_passed else '❌ 失敗'}")
    
    if test1_passed and test2_passed:
        print("\n🎉 所有測試通過！防護罩視覺效果正常工作")
    else:
        print("\n⚠️  部分測試失敗，需要檢查代碼")
