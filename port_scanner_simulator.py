import random
import time
import sys

# Taranacak varsayılan IP ve Port aralığı
DEFAULT_TARGET_IP = "192.168.1.1"  # Yerel ağ cihazını simüle eder
DEFAULT_PORT_RANGE = (1, 1024)

# Yaygın portlar ve servis isimleri
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    80: "HTTP",
    110: "POP3",
443: "HTTPS",
    3389: "RDP"
}

def scan_ports(target_ip, start_port, end_port):
    """
    Belirtilen port aralığında tarama işlemini simüle eder.
    Gerçek bağlantı yerine rastgele sonuçlar döndürür.
    """
    print(f"--- Port Tarama Başlatıldı ---")
    print(f"Hedef IP: {target_ip}")
    print(f"Port Aralığı: {start_port}-{end_port}")
    print("-" * 30)

    # Tarama başlangıç zamanı
    start_time = time.time()
    
    # Simülasyon sırasında bulunan açık port sayısı
    open_port_count = 0

    for port in range(start_port, end_port + 1):
        # Her port için rastgele bir durum belirle
        # ~%10 ihtimalle açık, ~%90 ihtimalle kapalı
        is_open = random.choices([True, False], weights=[1, 9], k=1)[0]
        
        # Simülasyon sırasında her 100 portta bir ilerleme mesajı göster
        if port % 100 == 0:
            sys.stdout.write(f"\rİlerliyor... Port {port}/{end_port}")
            sys.stdout.flush()
        
        if is_open:
            # Portu açık olarak işaretle ve servisi ekle
            service = COMMON_PORTS.get(port, "Bilinmeyen Servis")
            print(f"\n[+] Port {port:<5} | Durum: AÇIK | Servis: {service}")
            open_port_count += 1
            
        # Simülasyonun daha gerçekçi görünmesi için küçük bir bekleme süresi
        time.sleep(0.001) 

    # Tarama bitiş zamanı ve toplam süre
    end_time = time.time()
    elapsed_time = end_time - start_time
    
    print("-" * 30)
    print(f"Tarama Tamamlandı. ({open_port_count} açık port bulundu)")
    print(f"Geçen Süre: {elapsed_time:.2f} saniye")
    print("-" * 30)


if __name__ == "__main__":
    # Program çalıştırıldığında simülasyonu başlat
    # Bu kısmı daha sonra kullanıcı girdisi alacak şekilde düzenleyebilirsiniz.
    scan_ports(DEFAULT_TARGET_IP, DEFAULT_PORT_RANGE[0], DEFAULT_PORT_RANGE[1])