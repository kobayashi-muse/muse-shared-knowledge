# 主干分支保护参数清单（DH-10 第四节第 3 项）

仓：kobayashi-muse/muse-shared-knowledge；对象分支：main。
状态：清单就绪、未生效——开启须仓主在仓设置中执行（本节第 5 项，越界待确认）。

## 参数

1. 禁止直推 main：一切变更经 Pull Request 合入。
2. PR 必需批准：至少 1 个批准，且必须包含 CODEOWNERS owner 的批准（规则目录与黑板目录 owner＝chenguidong3-ai）。
3. 必需状态检查：检查来源按 app 钉死为 GitHub Actions 产生，不接受其他 app 或人工上报的同名 success 状态冒充。

## 两个静默失效点（配置时逐项避开）

1. 由 GITHUB_TOKEN 触发打开的 PR，其 workflow 处于待批准态，检查不会自动运行——配置时须预见，避免必需检查永远等不到结果。
2. workflow_dispatch 手动触发的检查不计入必需检查——不得把手动触发的工作流设为必需检查来源。

## 生效条件

- CODEOWNERS 文件落到仓根或 .github/ 目录（本节第 4 项，待仓主确认）；
- 仓设置开启主干分支保护或 ruleset（本节第 5 项，待仓主确认）。

两项未落地前，本清单仅为就绪清单，任何回报不得写成「已上锁」。
