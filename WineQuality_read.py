import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('winequality-red.csv')
print(df.info())
print(df.describe())

# 把所有列名的空格替换成下划线
df.columns = df.columns.str.replace(' ', '_')

print("\n📊 数据形状:", df.shape)
print("📋 列名:", df.columns.tolist())

print("\n📊 缺失值统计:")
print(df.isnull().sum())

print("📊 质量评分分布：")
print(df['quality'].value_counts().sort_index())

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
df['quality'].value_counts().sort_index().plot(kind='bar',color='skyblue',edgecolor='black')
plt.title('红葡萄酒质量评分分布')
plt.xlabel('质量评分')
plt.ylabel('数量')
plt.show()

# 按质量分组，计算所有指标的平均值
print("📊 不同质量等级的平均化学指标：")
print(df.groupby('quality').mean().round(2))

# 计算所有特征与 quality 的相关系数
print("📊 各特征与质量的相关性：")
print(df.corr()['quality'].sort_values(ascending=False))

# 按质量分组画箱线图
import seaborn as sns

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_csv('winequality-red.csv')
df.columns = df.columns.str.replace(' ', '_')

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

sns.boxplot(x='quality', y='alcohol', data=df, ax=axes[0],showfliers=False)
axes[0].set_title('不同质量等级的酒精含量')
axes[0].set_xlabel('质量评分')
axes[0].set_ylabel('酒精含量 (%)')

sns.boxplot(x='quality', y='volatile_acidity', data=df, ax=axes[1],showfliers=False)
axes[1].set_title('不同质量等级的挥发性酸度')
axes[1].set_xlabel('质量评分')
axes[1].set_ylabel('挥发性酸度 (g/L)')

plt.tight_layout()
plt.show()
# 创建质量等级标签
df['quality_label'] = pd.cut(df['quality'],
                              bins=[0, 5, 6, 10],
                              labels=['低质量', '中等', '高质量'])

# 透视表
pivot = df.groupby('quality_label')[['alcohol', 'volatile_acidity', 'citric_acid']].mean()
print(pivot)