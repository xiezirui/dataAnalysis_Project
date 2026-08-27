import numpy as np
import matplotlib.pyplot as plt

# 解决中文显示问题（Windows）
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

data = np.loadtxt('RC/data.csv', delimiter=",", skiprows=1)

freq = data[:, 0]
v_out = data[:, 1]

Vin = 5.0                     # 输入电压5V
A = v_out / Vin              # 电压增益
gain_dB = 20 * np.log10(A)    # 转换为分贝dB

# 绘图：波特图 幅频特性
plt.figure(figsize=(9,5))
plt.semilogx(freq, gain_dB, 'o-', alpha=0.7, label="实测数据")

plt.title("RC低通滤波器幅频特性波特图")
plt.xlabel("频率 f (Hz)")
plt.ylabel("增益 (dB)")
plt.grid(alpha=0.3, which="both")  # both：对数坐标轴显示全部网格
plt.legend()
plt.tight_layout()
plt.savefig("RC/rc_bode.png", dpi=300)
plt.show()

# 打印部分计算结果
print("频率(Hz)\tVout(V)\t增益(dB)")
for f,vo,g in zip(freq, v_out, gain_dB):
    print(f"{f:.0f}\t\t{vo:.2f}\t{g:.2f}")