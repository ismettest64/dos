y
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ping Test Aracı - Timeout sorunlarını test etmek için
"""

import subprocess
import time
import os

def test_ping(target_ip):
    """Ping testi yapar"""
    print(f"[+] {target_ip} adresine ping testi yapılıyor...")
    
    # Windows için ping komutu
    if os.name == 'nt':
        cmd = ['ping', '-n', '1', '-l', '32', '-w', '5000', target_ip]
    else:
        cmd = ['ping', '-c', '1', '-s', '32', '-W', '5', target_ip]
    
    try:
        print(f"[+] Komut: {' '.join(cmd)}")
        result = subprocess.run(cmd, 
                              capture_output=True, 
                              timeout=10,
                              text=True)
        
        print(f"[+] Return code: {result.returncode}")
        print(f"[+] STDOUT: {result.stdout}")
        print(f"[+] STDERR: {result.stderr}")
        
        if result.returncode == 0:
            print("[+] Ping başarılı!")
            return True
        else:
            print("[-] Ping başarısız!")
            return False
            
    except subprocess.TimeoutExpired:
        print("[-] Timeout hatası!")
        return False
    except Exception as e:
        print(f"[-] Hata: {e}")
        return False

def main():
    print("=" * 50)
    print("    PING TEST ARACI")
    print("=" * 50)
    
    # Test IP'leri
    test_ips = [
        "127.0.0.1",      # Localhost
        "8.8.8.8",        # Google DNS
        "1.1.1.1",        # Cloudflare DNS
    ]
    
    for ip in test_ips:
        print(f"\n--- {ip} Testi ---")
        success = test_ping(ip)
        time.sleep(1)
    
    # Kullanıcı IP'si
    user_ip = input("\nTest etmek istediğiniz IP adresini girin (boş bırakın): ").strip()
    if user_ip:
        print(f"\n--- {user_ip} Testi ---")
        test_ping(user_ip)

if __name__ == "__main__":
    main()
