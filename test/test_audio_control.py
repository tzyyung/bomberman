#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
音效控制測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_audio_control():
    """測試音效控制功能"""
    try:
        from audio_system import AudioSystem
        
        print("🎛️ 測試音效控制功能...")
        
        # 初始化Pygame
        pygame.init()
        
        # 創建音效系統
        audio_system = AudioSystem()
        
        print("✅ 音效系統創建成功")
        
        # 檢查初始狀態
        print(f"\n📊 初始狀態:")
        print(f"   背景音樂: {'開啟' if audio_system.background_music_enabled else '關閉'}")
        print(f"   音效: {'開啟' if audio_system.sound_effects_enabled else '關閉'}")
        
        # 測試背景音樂控制
        print("\n🎵 測試背景音樂控制...")
        
        print("   開啟背景音樂...")
        audio_system.set_background_music(True)
        time.sleep(2)
        
        print("   關閉背景音樂...")
        audio_system.set_background_music(False)
        time.sleep(1)
        
        print("   切換背景音樂...")
        audio_system.toggle_background_music()
        time.sleep(2)
        
        print("   再次切換背景音樂...")
        audio_system.toggle_background_music()
        time.sleep(1)
        
        # 測試音效控制
        print("\n🔊 測試音效控制...")
        
        print("   音效開啟時播放...")
        audio_system.set_sound_effects(True)
        audio_system.play_bomb_place_sound()
        time.sleep(0.5)
        
        print("   音效關閉時播放...")
        audio_system.set_sound_effects(False)
        audio_system.play_bomb_place_sound()
        time.sleep(0.5)
        
        print("   切換音效...")
        audio_system.toggle_sound_effects()
        audio_system.play_bomb_place_sound()
        time.sleep(0.5)
        
        # 測試音量控制
        print("\n🔉 測試音量控制...")
        
        print("   設置音量為25%...")
        audio_system.set_volume(0.25)
        audio_system.set_sound_effects(True)
        audio_system.play_bomb_place_sound()
        time.sleep(0.5)
        
        print("   設置音量為50%...")
        audio_system.set_volume(0.5)
        audio_system.play_bomb_place_sound()
        time.sleep(0.5)
        
        print("   設置音量為100%...")
        audio_system.set_volume(1.0)
        audio_system.play_bomb_place_sound()
        time.sleep(0.5)
        
        # 測試組合控制
        print("\n🎛️ 測試組合控制...")
        
        print("   只開啟音效，關閉背景音樂...")
        audio_system.set_sound_effects(True)
        audio_system.set_background_music(False)
        audio_system.play_bomb_place_sound()
        time.sleep(0.5)
        
        print("   只開啟背景音樂，關閉音效...")
        audio_system.set_sound_effects(False)
        audio_system.set_background_music(True)
        time.sleep(2)
        
        print("   全部關閉...")
        audio_system.set_sound_effects(False)
        audio_system.set_background_music(False)
        audio_system.play_bomb_place_sound()
        time.sleep(0.5)
        
        print("✅ 音效控制測試完成")
        
        pygame.quit()
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_game_audio_control():
    """測試遊戲中的音效控制"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("\n🎮 測試遊戲中的音效控制...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("遊戲音效控制測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 檢查初始狀態
        print(f"   初始背景音樂狀態: {'開啟' if game_engine.audio_system.background_music_enabled else '關閉'}")
        print(f"   初始音效狀態: {'開啟' if game_engine.audio_system.sound_effects_enabled else '關閉'}")
        
        # 模擬按鍵事件
        print("\n⌨️ 模擬按鍵事件...")
        
        # 模擬按M鍵切換背景音樂
        print("   按M鍵切換背景音樂...")
        m_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_m)
        game_engine.handle_event(m_event)
        time.sleep(1)
        
        # 模擬按S鍵切換音效
        print("   按S鍵切換音效...")
        s_event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_s)
        game_engine.handle_event(s_event)
        time.sleep(1)
        
        # 測試音效播放
        print("\n🔊 測試音效播放...")
        
        # 獲取玩家並放置炸彈
        player1 = game_engine.player_system.players[0]
        bomb_system = game_engine.bomb_system
        
        print("   放置炸彈（應該有音效）...")
        bomb_system.place_bomb(player1.grid_x, player1.grid_y, 1, player1.player_id, game_engine.audio_system)
        time.sleep(0.5)
        
        # 再次切換音效
        print("   再次按S鍵切換音效...")
        game_engine.handle_event(s_event)
        time.sleep(0.5)
        
        print("   放置炸彈（應該沒有音效）...")
        bomb_system.place_bomb(player1.grid_x + 1, player1.grid_y, 1, player1.player_id, game_engine.audio_system)
        time.sleep(0.5)
        
        print("✅ 遊戲音效控制測試完成")
        
        pygame.quit()
        return True
        
    except Exception as e:
        print(f"❌ 遊戲音效控制測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 音效控制測試")
    print("=" * 60)
    
    success1 = test_audio_control()
    success2 = test_game_audio_control()
    
    if success1 and success2:
        print("\n🎉 所有音效控制測試通過！")
        print("現在可以通過M鍵和S鍵控制音效了！")
        print("M鍵: 切換背景音樂")
        print("S鍵: 切換音效")
    else:
        print("\n❌ 音效控制測試失敗")

if __name__ == "__main__":
    main()
