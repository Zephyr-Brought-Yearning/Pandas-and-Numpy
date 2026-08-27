# Pandas 与 NumPy 数据分析练习

这个仓库记录 Python 数据分析阶段练习，包含 Titanic 生存率、红酒质量和电商销售三个小型案例，以及配套的学习路线与阶段笔记。

## 项目内容

| 案例 | 脚本 | 输入数据 | 主要内容 |
| --- | --- | --- | --- |
| Titanic | `titanic_read.py` | `titanic.csv` | 数据概览、缺失值处理、称谓与家庭规模特征、生存率分析 |
| 红酒质量 | `WineQuality_read.py` | `winequality-red.csv` | 描述统计、质量分布、相关性与箱线图 |
| 电商销售 | `ecommerce_sales_analytics.py` | `ecommerce_sales_analytics_5000.csv` | 折扣分组、营收相关性与品类分析 |

文档部分：

- `Python-AI学习路径.md`：整体学习路线。
- `阶段一.md`：Python 与数据处理基础笔记。
- `阶段二.md`：Pandas、NumPy 与数据分析进阶笔记。

`清洗后的数据.csv` 和 `幸存率分析报告.csv` 是 Titanic 脚本生成的示例结果。

## 环境要求

- Python 3.10 或更高版本
- 第三方依赖见 `requirements.txt`

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

python -m pip install -r requirements.txt
```

## 运行示例

请在仓库根目录运行，以便脚本找到同目录的数据集：

```bash
python titanic_read.py
python WineQuality_read.py
python ecommerce_sales_analytics.py
```

分析脚本可能打开图表窗口或覆盖同名 CSV 输出；重复运行前请确认是否需要保留旧结果。

## 自检

```bash
python -m compileall -q .
```

GitHub Actions 会在每次推送和 Pull Request 时运行语法检查。

## 数据说明

仓库中的数据集仅用于练习。继续维护时，应在数据文件附近或 README 中记录来源、许可、下载日期和字段说明。不要提交包含个人身份信息或其他敏感内容的数据。

## 维护方式

- 每个分析案例保持“一个主脚本、一个输入数据集、必要的示例输出”。
- 可复用逻辑逐步移动到独立函数，避免在同一脚本中重复导入和重复读取数据。
- 新增依赖时同步更新 `requirements.txt`。
- 缓存、虚拟环境、编辑器配置和临时输出由 `.gitignore` 排除。
- 详细协作约定见 `CONTRIBUTING.md`。

## 许可证

当前仓库尚未声明开源许可证。数据集与代码可能适用不同许可；开放复用前请确认数据来源条款，并添加合适的 `LICENSE` 和数据归属说明。
