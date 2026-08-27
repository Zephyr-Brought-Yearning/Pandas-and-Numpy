# 贡献与维护指南

## 修改流程

1. 更新默认分支并创建短期分支，例如 `docs/data-source` 或 `refactor/titanic`。
2. 每个提交只处理一个主题，建议使用 `docs:`、`fix:`、`feat:`、`refactor:`、`data:` 等前缀。
3. 较大修改通过 Pull Request 合并，说明分析目标、数据变化、结果变化和验证方式。

## 提交前检查

```bash
python -m pip install -r requirements.txt
python -m compileall -q .
```

运行受影响的分析脚本，并检查生成文件、图表标题和控制台结论是否与代码一致。

## 数据规则

- 为每个新数据集记录来源链接、许可、获取日期和字段含义。
- 不提交隐私数据、访问令牌或无法公开的数据。
- 大文件优先使用 Git LFS、Release 附件或可重复下载的数据源。
- 生成结果应能通过 README 中的命令重新得到。

## 日常维护

- 每月检查依赖更新和安全公告。
- 案例或运行方式变化时同步更新 README。
- 用 Issue 跟踪分析假设、缺陷和后续实验。
- 可复现的阶段成果使用语义化标签保存。
