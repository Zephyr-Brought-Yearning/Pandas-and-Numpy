# 🐍 Python 人工智能学习路径（由浅入深）

---

## 阶段一：Python 基础语法（2-4 周）

目标：掌握 Python 核心语法，能独立编写小型脚本。

### 知识点
- 变量、数据类型（int / float / str / bool / list / tuple / dict / set）
- 条件判断（if / elif / else）
- 循环（for / while）、列表推导式
- 函数定义、参数类型、lambda 表达式
- 文件读写（open / with / csv / json）
- 异常处理（try / except / finally）
- 模块与包管理（import / pip / 虚拟环境）

### 推荐资源
- 书籍：《Python编程：从入门到实践》
- 视频：B站 Python 入门系列
- 练习：LeetCode 简单题 30 道、HackerRank Python Track

### 小项目
- 命令行 Todo 应用
- 批量文件重命名工具
- 天气查询脚本（调公开 API）

---

## 阶段二：数据处理与分析（3-5 周）

目标：学会用 Python 高效处理和分析数据，这是 AI 的根基。

### 知识点
- NumPy：ndarray 操作、广播机制、矩阵运算、随机数
- Pandas：DataFrame 增删改查、groupby、merge、时间序列
- Matplotlib / Seaborn：折线图、柱状图、散点图、热力图
- 数据清洗：缺失值处理、异常值检测、类型转换

### 推荐资源
- 书籍：《利用Python进行数据分析》(Wes McKinney)
- 文档：NumPy / Pandas 官方教程
- 练习：Kaggle 上的 Pandas 微课程

### 小项目
- 电影评分数据分析（Kaggle MovieLens 数据集）
- 某电商销售数据探索性分析（EDA）
- 全球气温变化可视化

---

## 阶段三：数学基础与可视化（4-6 周）

目标：补齐 AI 必需的数学知识，并能用代码验证数学概念。

### 知识点
- 线性代数：向量、矩阵、特征值分解、SVD
- 概率与统计：分布、贝叶斯定理、假设检验、最大似然估计
- 微积分：导数、梯度、链式法则、偏导数
- 优化：梯度下降、学习率、凸优化概念

### 推荐资源
- 书籍：《深度学习》(花书) 第 2-4 章
- 视频：3Blue1Brown 线性代数 / 微积分本质
- 课程：吴恩达 Coursera 机器学习（数学部分）

### 实践
- 用 NumPy 手写梯度下降
- 用 Python 模拟中心极限定理
- 实现 PCA 降维（从零开始）

---

## 阶段四：机器学习入门（6-8 周）

目标：掌握经典 ML 算法，能独立完成端到端的 ML 项目。

### 知识点
- 机器学习分类：监督 / 无监督 / 半监督 / 强化学习
- 数据预处理：标准化、归一化、编码、特征工程
- 经典算法：线性回归、逻辑回归、决策树、随机森林、SVM、KNN、K-Means
- 模型评估：交叉验证、混淆矩阵、ROC/AUC、过拟合与欠拟合
- Scikit-learn：Pipeline、GridSearchCV、模型保存与加载

### 推荐资源
- 书籍：《Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow》
- 课程：吴恩达 Machine Learning
- 竞赛：Kaggle Titanic / House Prices

### 项目实战
- 房价预测（回归问题）
- 客户流失预测（分类问题）
- 手写数字识别（MNIST + 传统 ML）
- 客户分群（K-Means 聚类）

---

## 阶段五：深度学习（8-12 周）

目标：掌握神经网络原理与主流框架，进入 AI 核心领域。

### 知识点

#### 神经网络基础
- 感知机、激活函数（ReLU / Sigmoid / Tanh / Softmax）
- 前向传播与反向传播（手写推导）
- 损失函数（MSE / Cross-Entropy / Hinge Loss）
- 优化器（SGD / Adam / RMSprop / AdamW）
- 正则化（Dropout / BatchNorm / L1/L2）

#### 框架学习
- PyTorch（推荐优先）：Tensor / Autograd / nn.Module / DataLoader
- TensorFlow / Keras（按需了解）

#### 核心架构
- CNN：卷积、池化、ResNet、迁移学习
- RNN / LSTM / GRU：序列建模
- Transformer：自注意力机制、位置编码
- 生成模型：GAN、VAE、扩散模型概念

### 推荐资源
- 书籍：《动手学深度学习》(d2l.ai)
- 视频：李沐《动手学深度学习》系列
- 课程：Stanford CS231n（CV）/ CS224n（NLP）

### 项目实战
- 图像分类（CIFAR-10 / 自定义数据集 + 迁移学习）
- 文本情感分析（IMDB 影评分类）
- 图像风格迁移（Neural Style Transfer）
- 简单聊天机器人（Seq2Seq + Attention）

---

## 阶段六：AI 高级专题与方向深耕（12+ 周）

目标：选定方向深入，积累项目经验，达到求职或科研水平。

### 方向一：计算机视觉（CV）
- 目标检测（YOLO / Faster R-CNN）
- 图像分割（U-Net / Mask R-CNN）
- 多模态模型（CLIP / Stable Diffusion）
- 框架：OpenCV、HuggingFace Diffusers

### 方向二：自然语言处理（NLP）
- 词嵌入（Word2Vec / GloVe）
- 预训练模型（BERT / GPT 系列）
- 大语言模型微调（LoRA / QLoRA）
- 框架：HuggingFace Transformers、LangChain

### 方向三：强化学习（RL）
- 马尔可夫决策过程
- Q-Learning / DQN / Policy Gradient
- PPO / SAC 算法
- 框架：Gymnasium、Stable-Baselines3

### 方向四：MLOps 与工程化
- 模型部署（Flask / FastAPI / ONNX / TensorRT）
- 实验追踪（MLflow / Weights & Biases）
- 容器化（Docker）
- CI/CD 与模型监控

### 综合项目
- 端到端 AI 产品：训练 → 部署 → 提供 API
- 参加 Kaggle 竞赛冲击奖牌
- 复现一篇论文并开源代码
- 为开源项目贡献代码（如 HuggingFace Transformers）

---

## 📊 学习路线总览

```
Python基础 ──→ 数据处理 ──→ 数学基础 ──→ 机器学习 ──→ 深度学习 ──→ 方向深耕
  (2-4w)      (3-5w)      (4-6w)       (6-8w)      (8-12w)      (12w+)
                                                │
                                                ├── 计算机视觉
                                                ├── 自然语言处理
                                                ├── 强化学习
                                                └── MLOps 工程化
```

---

## 🛠 必备工具链

| 类别 | 工具 |
|------|------|
| IDE | VS Code / PyCharm / Jupyter Notebook |
| 环境管理 | Anaconda / Miniconda / Poetry |
| 版本控制 | Git + GitHub |
| 云计算 | Google Colab（免费 GPU）/ Kaggle Notebooks |
| 模型平台 | HuggingFace Hub |

---

## 💡 学习建议

1. **动手优先**：每学一个概念立刻写代码验证，不要只看不练
2. **项目驱动**：每个阶段至少完成 2 个小项目，代码上传 GitHub
3. **循序渐进**：不要跳过数学基础，它决定了你能走多远
4. **社区参与**：关注知乎 / Reddit r/MachineLearning / 即刻 AI 圈子
5. **持续追踪**：论文阅读习惯从 ArXiv Sanity 或 Papers With Code 开始
6. **记录输出**：写技术博客或笔记，教是最好的学

---

> 预计总时长：**6-12 个月**（全职学习），**1-2 年**（业余学习）
> 最终目标：能够独立完成 AI 项目，具备算法岗求职或科研能力
