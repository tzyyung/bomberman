# -*- coding: utf-8 -*-
"""
音效系統
負責遊戲音效和背景音樂的管理

功能說明:
- 程序化生成各種遊戲音效
- 管理背景音樂和音效的播放
- 提供音效開關控制
- 使用NumPy生成高質量音頻
- 支持立體聲音效
"""

import pygame  # Pygame遊戲開發庫
import os      # 操作系統相關功能
import numpy as np  # 數值計算庫，用於音頻生成

class AudioSystem:
    """
    音效管理系統
    
    這是遊戲中音效管理的核心類，負責：
    1. 程序化生成各種遊戲音效
    2. 管理音效的播放和停止
    3. 提供音效開關控制
    4. 生成背景音樂
    5. 處理音頻格式轉換
    """
    
    def __init__(self):
        """
        初始化音效系統
        
        功能:
        1. 初始化Pygame音頻混合器
        2. 設置音效存儲字典
        3. 配置音效控制選項
        4. 載入所有音效
        """
        # 初始化Pygame音頻混合器
        # frequency=22050: 採樣率22.05kHz
        # size=-16: 16位音頻
        # channels=2: 立體聲
        # buffer=512: 音頻緩衝區大小
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
        
        # 音效存儲字典
        # 存儲所有生成的音效對象
        self.sounds = {
            'bomb_place': None,        # 放置炸彈音效
            'bomb_explode': None,      # 炸彈爆炸音效
            'powerup_collect': None,   # 收集道具音效
            'player_death': None,      # 玩家死亡音效
            'background_music': None   # 背景音樂
        }
        
        # 音效控制選項
        self.background_music_enabled = False  # 預設關閉背景音樂（避免太吵）
        self.sound_effects_enabled = True      # 預設開啟音效
        
        # 載入所有音效
        self._load_sounds()
    
    def _load_sounds(self):
        """
        載入音效文件
        
        功能:
        1. 程序化生成各種遊戲音效
        2. 使用不同的音頻生成方法
        3. 處理音效生成錯誤
        """
        try:
            # 生成放置炸彈音效（短促的滴答聲）
            self.sounds['bomb_place'] = self._generate_tone(800, 0.1, 0.3)
            
            # 生成爆炸音效（低頻噪音）
            self.sounds['bomb_explode'] = self._generate_explosion_sound()
            
            # 生成收集道具音效（上升音調）
            self.sounds['powerup_collect'] = self._generate_powerup_sound()
            
            # 生成死亡音效（下降音調）
            self.sounds['player_death'] = self._generate_death_sound()
            
            # 生成勝利音效（歡快的音調）
            self.sounds['victory'] = self._generate_victory_sound()
            
            # 生成背景音樂（簡單的旋律）
            self.sounds['background_music'] = self._generate_background_music()
            
            pass  # 音效系統初始化成功
        except Exception as e:
            print(f"⚠️ 音效系統初始化失敗: {e}")
            # 如果生成音效失敗，設置為None
            for key in self.sounds:
                self.sounds[key] = None
    
    def _generate_tone(self, frequency, duration, volume=0.5):
        """生成純音調"""
        try:
            sample_rate = 22050
            frames = int(duration * sample_rate)
            arr = np.zeros((frames, 2))
            
            for i in range(frames):
                wave = volume * np.sin(2 * np.pi * frequency * i / sample_rate)
                arr[i] = [wave, wave]
            
            # 添加淡出效果
            fade_frames = int(0.05 * sample_rate)
            for i in range(fade_frames):
                fade = 1.0 - (i / fade_frames)
                arr[-(i+1)] *= fade
            
            # 轉換為16位整數
            arr = (arr * 32767).astype(np.int16)
            
            # 創建Pygame音效
            sound = pygame.sndarray.make_sound(arr)
            return sound
        except:
            return None
    
    def _generate_explosion_sound(self):
        """生成爆炸音效"""
        try:
            sample_rate = 22050
            duration = 0.5
            frames = int(duration * sample_rate)
            arr = np.zeros((frames, 2))
            
            for i in range(frames):
                # 混合多個頻率的噪音
                t = i / sample_rate
                wave = 0.3 * (
                    0.5 * np.sin(2 * np.pi * 100 * t) +
                    0.3 * np.sin(2 * np.pi * 200 * t) +
                    0.2 * np.sin(2 * np.pi * 400 * t) +
                    0.1 * np.random.normal(0, 1)
                )
                # 添加指數衰減
                wave *= np.exp(-t * 8)
                arr[i] = [wave, wave]
            
            # 轉換為16位整數
            arr = (arr * 32767).astype(np.int16)
            return pygame.sndarray.make_sound(arr)
        except:
            return None
    
    def _generate_powerup_sound(self):
        """生成收集道具音效"""
        try:
            sample_rate = 22050
            duration = 0.3
            frames = int(duration * sample_rate)
            arr = np.zeros((frames, 2))
            
            for i in range(frames):
                t = i / sample_rate
                # 上升的音調
                frequency = 400 + (t / duration) * 400
                wave = 0.4 * np.sin(2 * np.pi * frequency * t)
                arr[i] = [wave, wave]
            
            # 轉換為16位整數
            arr = (arr * 32767).astype(np.int16)
            return pygame.sndarray.make_sound(arr)
        except:
            return None
    
    def _generate_death_sound(self):
        """生成死亡音效"""
        try:
            sample_rate = 22050
            duration = 0.8
            frames = int(duration * sample_rate)
            arr = np.zeros((frames, 2))
            
            for i in range(frames):
                t = i / sample_rate
                # 下降的音調
                frequency = 600 - (t / duration) * 500
                wave = 0.3 * np.sin(2 * np.pi * frequency * t)
                # 添加顫音效果
                wave *= (1 + 0.1 * np.sin(2 * np.pi * 10 * t))
                arr[i] = [wave, wave]
            
            # 轉換為16位整數
            arr = (arr * 32767).astype(np.int16)
            return pygame.sndarray.make_sound(arr)
        except:
            return None
    
    def _generate_background_music(self):
        """生成背景音樂"""
        try:
            sample_rate = 22050
            duration = 10  # 10秒循環
            frames = int(duration * sample_rate)
            arr = np.zeros((frames, 2))
            
            # 簡單的旋律
            melody = [262, 294, 330, 349, 392, 440, 494, 523]  # C大調音階
            
            for i in range(frames):
                t = i / sample_rate
                # 選擇音符
                note_index = int(t * 2) % len(melody)
                frequency = melody[note_index]
                
                # 生成音符
                wave = 0.1 * np.sin(2 * np.pi * frequency * t)
                # 添加和聲
                wave += 0.05 * np.sin(2 * np.pi * frequency * 2 * t)
                wave += 0.03 * np.sin(2 * np.pi * frequency * 3 * t)
                
                arr[i] = [wave, wave]
            
            # 轉換為16位整數
            arr = (arr * 32767).astype(np.int16)
            return pygame.sndarray.make_sound(arr)
        except:
            return None
    
    def _generate_victory_sound(self):
        """生成勝利音效"""
        try:
            sample_rate = 22050
            duration = 2.0  # 2秒
            frames = int(duration * sample_rate)
            arr = np.zeros((frames, 2))
            
            # 勝利音效：上升的音階
            victory_notes = [523, 659, 784, 1047]  # C5, E5, G5, C6
            
            for i in range(frames):
                t = i / sample_rate
                wave = 0
                
                # 播放每個音符
                for j, frequency in enumerate(victory_notes):
                    note_start = j * 0.4  # 每個音符0.4秒
                    note_end = note_start + 0.3
                    
                    if note_start <= t <= note_end:
                        # 生成音符
                        note_wave = 0.3 * np.sin(2 * np.pi * frequency * (t - note_start))
                        # 添加淡入淡出
                        fade_in = min(1.0, (t - note_start) / 0.05)
                        fade_out = min(1.0, (note_end - t) / 0.05)
                        wave += note_wave * fade_in * fade_out
                
                arr[i] = [wave, wave]
            
            # 轉換為16位整數
            arr = (arr * 32767).astype(np.int16)
            return pygame.sndarray.make_sound(arr)
        except:
            return None
    
    def play_background_music(self):
        """播放背景音樂"""
        if self.background_music_enabled and self.sounds['background_music']:
            # 循環播放背景音樂
            self.sounds['background_music'].play(-1)
    
    def play_bomb_place_sound(self):
        """播放放置炸彈音效"""
        if self.sound_effects_enabled and self.sounds['bomb_place']:
            self.sounds['bomb_place'].play()
    
    def play_bomb_explode_sound(self):
        """播放炸彈爆炸音效"""
        if self.sound_effects_enabled and self.sounds['bomb_explode']:
            self.sounds['bomb_explode'].play()
    
    def play_powerup_sound(self):
        """播放收集道具音效"""
        if self.sound_effects_enabled and self.sounds['powerup_collect']:
            self.sounds['powerup_collect'].play()
    
    def play_death_sound(self):
        """播放死亡音效"""
        if self.sound_effects_enabled and self.sounds['player_death']:
            self.sounds['player_death'].play()
    
    def play_victory_sound(self):
        """播放勝利音效"""
        if self.sound_effects_enabled and self.sounds['victory']:
            self.sounds['victory'].play()
    
    def stop_background_music(self):
        """停止背景音樂"""
        pygame.mixer.music.stop()
    
    def set_volume(self, volume):
        """設置音量 (0.0 - 1.0)"""
        pygame.mixer.music.set_volume(volume)
        for sound in self.sounds.values():
            if sound:
                sound.set_volume(volume)
    
    def toggle_background_music(self):
        """切換背景音樂開關"""
        self.background_music_enabled = not self.background_music_enabled
        if self.background_music_enabled:
            self.play_background_music()
        else:
            self.stop_background_music()
        return self.background_music_enabled
    
    def toggle_sound_effects(self):
        """切換音效開關"""
        self.sound_effects_enabled = not self.sound_effects_enabled
        return self.sound_effects_enabled
    
    def set_background_music(self, enabled):
        """設置背景音樂開關"""
        self.background_music_enabled = enabled
        if enabled:
            self.play_background_music()
        else:
            self.stop_background_music()
    
    def set_sound_effects(self, enabled):
        """設置音效開關"""
        self.sound_effects_enabled = enabled
