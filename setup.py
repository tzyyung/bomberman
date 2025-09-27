#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
炸彈超人遊戲安裝腳本
自動安裝依賴並驗證環境
"""

import subprocess
import sys
import os

def install_requirements():
    """安裝依賴套件"""
    print("正在安裝依賴套件...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ 依賴套件安裝成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 依賴套件安裝失敗: {e}")
        return False

def verify_pygame():
    """驗證Pygame安裝"""
    try:
        import pygame
        print(f"✅ Pygame {pygame.version.ver} 安裝成功")
        return True
    except ImportError:
        print("❌ Pygame 未正確安裝")
        return False

def run_tests():
    """運行測試"""
    print("\n正在運行遊戲測試...")
    try:
        result = subprocess.run([sys.executable, "test_game.py"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ 遊戲測試通過")
            return True
        else:
            print(f"❌ 遊戲測試失敗: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 測試運行失敗: {e}")
        return False

def main():
    """主安裝函數"""
    print("🎮 炸彈超人遊戲安裝程序")
    print("=" * 40)
    
    # 檢查Python版本
    if sys.version_info < (3, 7):
        print("❌ 需要Python 3.7或更高版本")
        return False
    
    print(f"✅ Python {sys.version.split()[0]} 版本符合要求")
    
    # 安裝依賴
    if not install_requirements():
        return False
    
    # 驗證Pygame
    if not verify_pygame():
        return False
    
    # 運行測試
    if not run_tests():
        return False
    
    print("\n🎉 安裝完成！")
    print("\n運行 'python main.py' 開始遊戲！")
    print("運行 'python test_game.py' 進行測試！")
    
    return True

if __name__ == "__main__":
    main()
