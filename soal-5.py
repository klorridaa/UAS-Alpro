# a. Impor library
import random
import numpy as np
import pandas as pd

# b. List of dictionary berisi 25 data log
status_list = [200, 403, 404, 500]

data_log = []
for i in range(25):
    log = {
        "ip": f"192.168.1.{random.randint(1, 254)}",
        "response_time": round(random.uniform(0.5, 5.0), 2),
        "status_code": random.choice(status_list)
    }
    data_log.append(log)

# c. Ubah menjadi DataFrame df
df = pd.DataFrame(data_log)
print("DataFrame log:")
print(df)

# d. NumPy untuk menghitung rata-rata response_time
rata_rata = np.mean(df["response_time"].to_numpy())
print(f"\nRata-rata response_time: {rata_rata:.2f} detik")

# e. Pandas untuk menyaring log dengan status_code == 500
log_500 = df[df["status_code"] == 500]
print("\nLog dengan status_code 500:")
print(log_500)