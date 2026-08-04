import numpy as np
import pandas as pd


df=pd.read_csv('ecommerce_sales_analytics_5000.csv')
print(df.info())
print(df.describe(include='all'))
print(df.shape)
print(df.columns.to_list())

print(df.isnull().sum())
if df.isnull().sum().sum() == 0:
    print("没有缺失值")
else:
    print(f'有{df.isnull().sum().sum()}缺失值')
bins=[0,0.05,0.10,0.15,0.20,0.25,0.30,0.35]
labels = ['0-0.05','0.06-0.10','0.11-0.15','0.16-0.20','0.21-0.25','0.26-0.30','0.31-0.35']
df['discountGroup']=pd.cut(df['discount'],bins=bins,labels=labels)
print(df.groupby('discountGroup')['revenue'].mean().round(2).sort_values(ascending=False))
numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
print(df[numeric_cols].corr()['revenue'].sort_values(ascending=False))
print(df.groupby(['unit_price','quantity'])['revenue'].mean().sort_values(ascending=False))
print("单价和数量越高营利就越高，折扣越大营利越低")
print(df.groupby('discountGroup')['quantity'].mean().sort_values(ascending=False))
category_revenue=df.groupby('product_category')['revenue'].sum().sort_values(ascending=False)
print("📊 各品类销售额:")
print(category_revenue)
category_quantity=df.groupby('product_category')['quantity'].sum().sort_values(ascending=False)
print("\n📊 各品类销量:")
print(category_quantity)
category_unit_price=df.groupby('product_category')['unit_price'].mean().sort_values(ascending=False)
print("\n📊 各品类平均单价:")
print(category_unit_price)
# 按折扣分组，看各品类销量变化
discount_sales = df.groupby(['discountGroup', 'product_category'])['quantity'].sum().unstack()

print("📊 不同折扣区间的品类销量:")
print(discount_sales)