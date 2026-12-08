# a. Class TargetServer
class TargetServer:
    # b. Constructor dengan parameter hostname, ip_address, port_ssh
    def __init__(self, hostname, ip_address, port_ssh):
        self.hostname = hostname
        self.ip_address = ip_address
        # c. Atribut protected (diawali satu underscore)
        # Lewat setter agar nilai awal juga ikut divalidasi
        self.port_ssh = port_ssh

    # d. Property (getter)
    @property
    def port_ssh(self):
        return self._port_ssh

    # d. Setter dengan validasi
    @port_ssh.setter
    def port_ssh(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError("Port SSH harus berupa integer!")
        if value < 1 or value > 65535:
            raise ValueError("Port SSH harus berada di antara 1 dan 65535!")
        self._port_ssh = value


# e. Instansiasi server1
server1 = TargetServer("Web-Server", "192.168.1.5", 22)
print(f"Hostname : {server1.hostname}")
print(f"IP       : {server1.ip_address}")
print(f"Port SSH : {server1.port_ssh}")

# f. Uji coba ubah port menjadi 70000 di dalam try-except
try:
    server1.port_ssh = 70000
except ValueError as e:
    print(f"Error: {e}")

print(f"Port SSH sekarang: {server1.port_ssh}")