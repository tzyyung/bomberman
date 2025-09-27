#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
中文字體檢測腳本
檢查系統中可用的中文字體
"""

import sys
import os
import pygame

# 添加src目錄到Python路徑
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def check_fonts():
    """檢查可用的中文字體"""
    print("🔍 檢查系統中文字體...")
    
    pygame.init()
    
    # 常見的中文字體路徑
    font_paths = [
        # macOS 系統字體
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Light.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/System/Library/Fonts/STHeiti Heavy.ttc",
        "/System/Library/Fonts/Arial Unicode.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        
        # Windows 系統字體
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/simsun.ttc",
        "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/msyhbd.ttc",
        
        # Linux 系統字體
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    
    available_fonts = []
    
    for font_path in font_paths:
        if os.path.exists(font_path):
            try:
                font = pygame.font.Font(font_path, 24)
                # 測試中文字符渲染
                test_surface = font.render("測試", True, (255, 255, 255))
                if test_surface.get_width() > 0:
                    available_fonts.append(font_path)
                    print(f"✅ {font_path}")
                else:
                    print(f"⚠️  {font_path} (無法渲染中文)")
            except Exception as e:
                print(f"❌ {font_path} (錯誤: {e})")
        else:
            print(f"❌ {font_path} (文件不存在)")
    
    print(f"\n📊 找到 {len(available_fonts)} 個可用的中文字體")
    
    if available_fonts:
        print("\n🎉 推薦使用以下字體:")
        for font in available_fonts[:3]:  # 顯示前3個
            print(f"   {font}")
    else:
        print("\n⚠️  未找到可用的中文字體，將使用默認字體")
        print("   建議安裝中文字體包")
    
    pygame.quit()
    return available_fonts

def test_chinese_display():
    """測試中文顯示"""
    print("\n🧪 測試中文顯示...")
    
    try:
        pygame.init()
        screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("中文字體測試")
        
        # 嘗試載入字體
        font = None
        font_paths = [
            "/System/Library/Fonts/PingFang.ttc",
            "/System/Library/Fonts/STHeiti Light.ttc",
            "/System/Library/Fonts/Arial Unicode.ttf",
        ]
        
        for font_path in font_paths:
            if os.path.exists(font_path):
                try:
                    font = pygame.font.Font(font_path, 36)
                    break
                except:
                    continue
        
        if font is None:
            font = pygame.font.Font(None, 36)
            print("⚠️  使用默認字體")
        else:
            print("✅ 成功載入中文字體")
        
        # 測試文字
        test_texts = [
            "炸彈超人遊戲",
            "玩家1: WASD移動",
            "玩家2: 方向鍵移動",
            "按空白鍵放置炸彈",
            "按ESC暫停遊戲"
        ]
        
        screen.fill((0, 0, 0))
        
        for i, text in enumerate(test_texts):
            text_surface = font.render(text, True, (255, 255, 255))
            screen.blit(text_surface, (50, 50 + i * 50))
        
        pygame.display.flip()
        
        print("✅ 中文顯示測試完成")
        print("   如果看到亂碼，請檢查字體設置")
        
        # 等待3秒
        pygame.time.wait(3000)
        pygame.quit()
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")

def main():
    """主函數"""
    print("🎮 炸彈超人遊戲 - 中文字體檢測")
    print("=" * 50)
    
    available_fonts = check_fonts()
    test_chinese_display()
    
    if available_fonts:
        print("\n🎉 字體檢測完成！遊戲應該可以正常顯示中文")
    else:
        print("\n⚠️  建議安裝中文字體以獲得最佳體驗")

if __name__ == "__main__":
    main()
