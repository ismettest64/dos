#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Replit için Ping DoS Başlatıcı
Bu dosya Replit'te otomatik olarak çalışacak
"""

import os
import sys
import subprocess

def check_ping_available():
    """Ping komutunun mevcut olup olmadığını kontrol et"""
    try:
        if os.name == 'nt':
            result = subprocess.run(['ping', '-n', '1', '127.0.0.1'], 
                                  capture_output=True, timeout=5)
        else:
            result = subprocess.run(['ping', '-c', '1', '127.0.0.1'], 
                                  capture_output=True, timeout=5)
        return result.returncode == 0
    except:
        return False

def main():
    print("=" * 60)
    print("    REPLIT PING DoS BAŞLATICI")
    print("=" * 60)
    
    # Ping komutunu kontrol et
    if not check_ping_available():
        print("[-] Ping komutu mevcut değil!")
        print("[-] Replit'te ping komutu kısıtlı olabilir.")
        print("[-] Alternatif test yöntemleri kullanılacak...")
        return
    
    print("[+] Ping komutu mevcut!")
    print("[+] DoS saldırısı başlatılıyor...")
    
    # Ana scripti çalıştır
    try:
        import ping_dos_advanced
        ping_dos_advanced.main()
    except Exception as e:
        print(f"[-] Hata: {e}")
        print("[-] Manuel olarak çalıştırın: python ping_dos_advanced.py")

if __name__ == "__main__":
    main()
