import random

# a. Set ip_blacklist (minimal 10 IP)
ip_blacklist = {
    "192.168.1.10", "10.0.0.5", "172.16.0.9", "203.0.113.7", "198.51.100.23",
    "45.33.32.156", "185.220.101.4", "91.121.87.10", "103.21.244.0", "66.249.66.1"
}

# b. Set ip_aktif (5 IP dari blacklist + 5 IP aman)
ip_dari_blacklist = set(list(ip_blacklist)[:5])
ip_aman = {"192.168.1.20", "192.168.1.21", "10.0.0.20", "172.16.0.50", "192.168.100.5"}
ip_aktif = ip_dari_blacklist | ip_aman

# c. Intersection (&) untuk mencari IP aktif yang ada di blacklist
ip_aktif_blacklist = ip_aktif & ip_blacklist
print("IP aktif yang ada di blacklist:")
print(ip_aktif_blacklist)

# d. Dictionary skor_risiko (skor acak 0-10)
skor_risiko = {ip: random.randint(0, 10) for ip in ip_aktif}
print("\nSkor risiko:")
print(skor_risiko)

# e. Dictionary comprehension: hanya IP dengan skor >= 7
ip_kritis = {ip: skor for ip, skor in skor_risiko.items() if skor >= 7}
print("\nIP kritis (skor >= 7):")
print(ip_kritis)