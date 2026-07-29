import pandas as pd
# 1. 加载数据（修正了拼写错误：datasciencedojo）
df = pd.read_csv('titanic.csv')

# 2. 数据概览 - 三板斧
print("===== 数据概览 =====")
print(df.head())
print(df.info())
print(df.describe())

# 3. 数据形状和列名
print("\n📊 数据形状:", df.shape)
print("📋 列名:", df.columns.tolist())

# 4. 总存活率
print(f"\n💀 总存活率: {df['Survived'].mean():.2%}")

# 5. 按性别统计存活率（注意：Survived 要加引号）
print("\n👫 按性别统计存活率:")
print(df.groupby('Sex')['Survived'].mean())

# 6. 按舱位统计存活率
print("\n🚢 按舱位统计存活率:")
print(df.groupby('Pclass')['Survived'].mean())

import pandas as pd

# 1. 加载数据
df = pd.read_csv('titanic.csv')
print("===== 数据概览 =====")
print(df.info())

# 2. 缺失值统计
print("\n📊 缺失值统计:")
print(df.isnull().sum())

# 3. 处理缺失值 (修正写法，避免警告)
# 3.1 用中位数填充年龄
age_median = df['Age'].median()
df['Age'] = df['Age'].fillna(age_median)  # 不再使用 inplace=True
print(f"\n✅ 年龄缺失值已填充，剩余: {df['Age'].isnull().sum()}")

# 3.2 用众数填充登船港口
embarked_mode = df['Embarked'].mode()[0]
df['Embarked'] = df['Embarked'].fillna(embarked_mode)  # 不再使用 inplace=True
print(f"✅ 登船港口缺失值已填充，剩余: {df['Embarked'].isnull().sum()}")

# 4. 再次检查
print("\n📊 清洗后缺失值统计:")
print(df.isnull().sum())

# 5. 从名字中提取称谓 (Title)
df['Title'] = df['Name'].str.extract(r'([A-Za-z]+)\.', expand=False)
print("\n📊 称谓分布:")
print(df['Title'].value_counts())

# 1. 按称谓统计幸存率
print("=" * 40)
print("按称谓统计幸存率：")
print(df.groupby('Title')['Survived'].mean().sort_values(ascending=False))

# 2. 再看一下年龄分布和幸存者的年龄分布
print("=" * 40)
print("\n幸存者的年龄分布：")
print(df[df['Survived'] == 1]['Age'].describe())
print("\n遇难者的年龄分布：")
print(df[df['Survived'] == 0]['Age'].describe())

import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 按称谓统计幸存率
title_survival = df.groupby('Title')['Survived'].mean().sort_values(ascending=False)

# 画图
plt.figure(figsize=(12, 6))
title_survival.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('泰坦尼克号：不同称谓的幸存率')
plt.xlabel('称谓')
plt.ylabel('幸存率')
plt.xticks(rotation=45)
plt.axhline(y=0.3838, color='red', linestyle='--', label='总幸存率 38.38%')
plt.legend()
plt.tight_layout()
plt.show()

# 创建一个新列：家庭总人数 (自己 + SibSp + Parch)
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

# 按家庭规模统计平均存活率
family_survival = df.groupby('FamilySize')['Survived'].mean().reset_index()
print(family_survival)

df.to_csv('清洗后的数据.csv', index=False)   # 保存 CSV
# 把今天的分析结果自动保存成 CSV 报告
summary = df.groupby('Title')['Survived'].mean().reset_index()
summary.to_csv('幸存率分析报告.csv', index=False)