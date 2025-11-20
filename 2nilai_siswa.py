import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 12
data = pd.read_csv('2nilai_siswa.csv')

# 17-21
data.info()
data.head()
data.describe()

# 23-35
print("Rata-rata:", data['Nilai'].mean())
print("Median:", data['Nilai'].median())
print("Modus:", data['Nilai'].mode()[0])

# 27-28
matematika = data[data['Mapel'] == 'Matematika']
print(matematika)

# 31
data.groupby('Mapel')['Nilai'].agg(['max','min'])


# 33-38
rata = data.groupby('Mapel')['Nilai'].mean() 
rata.plot(kind='bar')
plt.title('Rata-Rata Nilai per Mapel')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai Rata-Rata')
plt.show()