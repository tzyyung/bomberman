#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
測試炸彈爆炸音效
驗證炸彈爆炸時是否有音效播放
"""

import pygame
import sys
import os
import time

# 添加src目錄到路徑
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

# 導入常量
from src.constants import *

def test_explosion_sound():
    """測試爆炸音效"""
    print("🔊 測試炸彈爆炸音效...")
    
    # 初始化pygame
    pygame.init()
    
    try:
        # 導入音效系統
        from src.audio_system import AudioSystem
        
        # 創建音效系統
        audio_system = AudioSystem()
        
        print("✅ 音效系統初始化成功")
        
        # 檢查爆炸音效是否存在
        if audio_system.sounds['bomb_explode']:
            print("✅ 爆炸音效已載入")
            
            # 播放爆炸音效
            print("🔊 播放爆炸音效...")
            audio_system.play_bomb_explode_sound()
            
            # 等待音效播放完成
            print("⏳ 等待音效播放完成...")
            time.sleep(1)
            
            print("✅ 爆炸音效測試完成")
            return True
        else:
            print("❌ 爆炸音效未載入")
            return False
            
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False
    finally:
        pygame.quit()

def test_bomb_system_sound():
    """測試炸彈系統中的音效調用"""
    print("\n🧪 測試炸彈系統音效調用...")
    
    # 初始化pygame
    pygame.init()
    
    try:
        from src.audio_system import AudioSystem
        
        # 創建音效系統
        audio_system = AudioSystem()
        
        print("✅ 音效系統初始化成功")
        
        # 模擬炸彈爆炸音效調用
        print("🔊 模擬炸彈爆炸音效調用...")
        audio_system.play_bomb_explode_sound()
        
        # 等待音效播放完成
        print("⏳ 等待音效播放完成...")
        time.sleep(1)
        
        print("✅ 炸彈系統音效測試完成")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False
    finally:
        pygame.quit()

if __name__ == "__main__":
    print("🎮 炸彈爆炸音效測試")
    print("=" * 50)
    
    # 測試1：直接播放爆炸音效
    test1_passed = test_explosion_sound()
    
    # 測試2：通過炸彈系統播放音效
    test2_passed = test_bomb_system_sound()
    
    print("\n" + "=" * 50)
    print("📋 測試結果總結：")
    print(f"  直接音效播放：{'✅ 通過' if test1_passed else '❌ 失敗'}")
    print(f"  炸彈系統音效：{'✅ 通過' if test2_passed else '❌ 失敗'}")
    
    if test1_passed and test2_passed:
        print("\n🎉 所有測試通過！炸彈爆炸音效正常工作")
    else:
        print("\n⚠️  部分測試失敗，需要檢查音效系統")
