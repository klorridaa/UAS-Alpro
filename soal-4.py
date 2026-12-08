# a. Impor ABC dan abstractmethod
from abc import ABC, abstractmethod

# b. Abstract Class CyberAttack
class CyberAttack(ABC):
    @abstractmethod
    def launch_attack(self):
        pass

# c. Child Class DDoS
class DDoS(CyberAttack):
    def launch_attack(self):
        print("Menjalankan serangan DDoS!")

# d. Child Class Phishing
class Phishing(CyberAttack):
    def launch_attack(self):
        print("Menjalankan serangan Phishing!")

# e. List daftar_serangan berisi objek DDoS() dan Phishing()
daftar_serangan = [DDoS(), Phishing()]

# f. Perulangan for dan panggil launch_attack() pada setiap objek
for serangan in daftar_serangan:
    serangan.launch_attack()