#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
音效系統測試腳本
"""

import sys
import os
import pygame
import time

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_audio_system():
    """測試音效系統"""
    try:
        from audio_system import AudioSystem
        
        print("🎵 測試音效系統...")
        
        # 初始化Pygame
        pygame.init()
        
        # 創建音效系統
        audio_system = AudioSystem()
        
        print("✅ 音效系統創建成功")
        
        # 檢查音效是否載入
        print("\n🔍 檢查音效載入狀態:")
        for sound_name, sound in audio_system.sounds.items():
            status = "✅ 已載入" if sound else "❌ 未載入"
            print(f"   {sound_name}: {status}")
        
        # 測試背景音樂
        print("\n🎶 測試背景音樂...")
        audio_system.play_background_music()
        time.sleep(2)  # 播放2秒
        audio_system.stop_background_music()
        print("✅ 背景音樂測試完成")
        
        # 測試各種音效
        print("\n🔊 測試各種音效...")
        
        print("   測試放置炸彈音效...")
        audio_system.play_bomb_place_sound()
        time.sleep(0.5)
        
        print("   測試爆炸音效...")
        audio_system.play_bomb_explode_sound()
        time.sleep(0.8)
        
        print("   測試收集道具音效...")
        audio_system.play_powerup_sound()
        time.sleep(0.5)
        
        print("   測試死亡音效...")
        audio_system.play_death_sound()
        time.sleep(1.0)
        
        print("✅ 所有音效測試完成")
        
        # 測試音量控制
        print("\n🔉 測試音量控制...")
        audio_system.set_volume(0.5)
        print("   設置音量為50%")
        audio_system.play_bomb_place_sound()
        time.sleep(0.5)
        
        audio_system.set_volume(1.0)
        print("   設置音量為100%")
        audio_system.play_bomb_place_sound()
        time.sleep(0.5)
        
        print("✅ 音量控制測試完成")
        
        pygame.quit()
        
        # 檢查是否有音效載入失敗
        failed_sounds = [name for name, sound in audio_system.sounds.items() if sound is None]
        if failed_sounds:
            print(f"⚠️ 以下音效載入失敗: {failed_sounds}")
            return False
        else:
            print("🎉 音效系統完全正常！")
            return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_audio_in_game():
    """測試遊戲中的音效"""
    try:
        from game_engine import GameEngine
        import constants
        
        print("\n🎮 測試遊戲中的音效...")
        
        # 初始化Pygame
        pygame.init()
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption("遊戲音效測試")
        
        # 創建遊戲引擎
        game_engine = GameEngine(screen)
        game_engine.game_state = constants.GAME_PLAYING
        
        print("✅ 遊戲引擎創建成功")
        
        # 獲取玩家
        player1 = game_engine.player_system.players[0]
        bomb_system = game_engine.bomb_system
        powerup_system = game_engine.powerup_system
        
        print(f"✅ 玩家1位置: ({player1.grid_x}, {player1.grid_y})")
        
        # 測試放置炸彈音效
        print("\n💣 測試放置炸彈音效...")
        bomb_system.place_bomb(player1.grid_x, player1.grid_y, 1, player1.player_id, game_engine.audio_system)
        time.sleep(0.5)
        
        # 測試爆炸音效
        print("💥 測試爆炸音效...")
        # 手動觸發爆炸
        for bomb in bomb_system.bombs:
            bomb.explode_immediately()
        game_engine.bomb_system._explode_bomb(bomb_system.bombs[0], game_engine.map_system, powerup_system, game_engine.audio_system)
        time.sleep(1.0)
        
        # 測試收集道具音效
        print("🎁 測試收集道具音效...")
        powerup_system.spawn_powerup(player1.grid_x, player1.grid_y)
        powerup = powerup_system.check_collision(player1.rect)
        if powerup:
            player1.collect_powerup(powerup)
            powerup_system.remove_powerup(powerup)
            game_engine.audio_system.play_powerup_sound()
        time.sleep(0.5)
        
        # 測試死亡音效
        print("💀 測試死亡音效...")
        player1.die()
        game_engine.audio_system.play_death_sound()
        time.sleep(1.0)
        
        print("✅ 遊戲中音效測試完成")
        
        pygame.quit()
        return True
        
    except Exception as e:
        print(f"❌ 遊戲音效測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 音效系統測試")
    print("=" * 60)
    
    success1 = test_audio_system()
    success2 = test_audio_in_game()
    
    if success1 and success2:
        print("\n🎉 所有音效系統測試通過！")
        print("遊戲現在有完整的音效和音樂了！")
    else:
        print("\n❌ 音效系統測試失敗")

if __name__ == "__main__":
    main()
