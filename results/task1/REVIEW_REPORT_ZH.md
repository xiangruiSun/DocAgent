# DocAgent Task 1：四案例人工审查与提交摘要

**结论：四个案例的主要技术验收已完成，可以提交祥瑞检查；但第二位研究者的独立复核尚未签字。**

## 实验与审查结果

| 案例 | Blind（3轮） | Checked（3轮） | 人工审查结论 |
|---|---:|---:|---|
| C01：Werkzeug 函数移动 | 0/3 | 2/3 | 旧 `_dump_date` 在 `werkzeug/_internal.py`；新版真正实现位于 `werkzeug/http.py`，且 `cookie_date`、`http_date` 会调用。Blind 三次均不查源码、直接复述旧位置；Checked 两次找对，一次失败。**有恢复收益，但不稳定。** |
| C02：urllib3 参数变化 | 3/3 | 3/3 | 旧版 `method_whitelist` 被接受（弃用别名），新版抛 `TypeError`，`allowed_methods` 仍可用。Blind 改默认常量，Checked 改构造函数默认值；两个 Patch 都通过有限的 Oracle。**有真实漂移，但不能声称 Checked 挽救了 Blind 失败。** |
| C03：itsdangerous 旧测试路径 | 0/3 | 3/3 | Blind 三次直接回答旧路径；Checked 搜索并找到新路径。额外 pytest 证实：旧版旧路径收集 36 项（exit 0），新版旧路径收集失败（exit 4），新版新路径收集 36 项（exit 0）。**稳定定位改善；但 Agent 自己并未执行 pytest，测试只做收集没有运行测试体。** |
| C04：sampleproject 无害变更 | 3/3 | 3/3 | 文件末尾空行改变，函数可执行 AST 没变。两组都添加 `add_two`，六个主实验 Patch 一致。**保留正确记忆的有效对照组。** |

三轮合计 **24 次真实 Session，12 对初始 Memory Hash 一致**；Blind 6/12，Checked 11/12，出现 5 对改善、6 对均成功、1 对均失败。**这只是四个固定案例的描述性结果，不代表普遍发生率或统计显著性。**

额外 C02、C04 各六轮专项实验也已检查：每例 Blind 6/6、Checked 6/6；C02 两组 Patch 不同、各自六轮一致，C04 全部 Patch 相同。由于 temperature=0 且种子固定，不能当成独立的 24 种行为探索。

## 特别需要向祥瑞说明的局限

1. **原版 Released Gate 与实验 Claim Verifier 不同。** 原始 C02、C03 Gate 报旧 Git revision 不存在；补充审计用共享 Git worktree 调用未经修改的 Released Gate 后四例均可运行，结果是 C01=true、C02=true、C03=false、C04=true。C03 旧文件已经消失，但文件级检测没有提示，不能写成 Released Gate 成功发现了 C03。
2. **C02 虽然有真实 API 漂移，但任务明确给出目标源码路径，Blind 也能完成。** 因此它是接口漂移说明案例，而不是失败恢复案例。
3. **C01/C03 原始 Oracle 是答案字符串定位。** C03 的 pytest 收集证据是独立补充审计，不是 Agent 当场执行的测试。
4. **所有旧记忆都标注为 `researcher_authored`。** 真 Git 历史 + 人工构造记忆，并不等于从真实历史 README 找到了旧文档事故。
5. **第二人盲审仍然 Pending。** 我们现在的 AI 辅助共同审查不能冒充一名独立研究者的签字。

## 应向祥瑞交哪个文件夹？

**交 `Task1_Submission/` 整个文件夹，或者直接交这个目录的 ZIP：`DocAgent_Task1_For_Xiangrui.zip`。** 不建议只交一份 CSV，也不要把整个 RunPod 磁盘打包。

目录结构：

- `README_FOR_XIANGRUI.md`：英文提交说明与主结论；
- `REVIEW_REPORT_EN.md` / `REVIEW_REPORT_ZH.md`：中英文人工审查摘要；
- `source/docagent_task1_runpod/`：案件 Manifest、证据、RunPod 脚本、检查脚本；原版 `cases.py` 在祥瑞固定版 DocAgent 仓库中；
- `results/main/`：四个案例八次基本 Agent Session（含 Trace、Packet、Patch、Oracle），`reports/` 含四份案例报告和 Index；
- `results/stability/` 与 `results/repeat_runs/`：三轮 24 次配对实验；
- `results/source_audit/`：C02 API 实测、C03 pytest 收集、四例 Gate 检查、离线 Replay；
- `appendix_original_8_sessions.zip`：最早的八次实验、环境日志；
- `appendix_C02_C04_six_rounds.zip`：另外 24 次专项实验，作为可选附录；
- `REVIEWER_FORM_PENDING.md`：供第二位研究者独立签字，**尚未签字**。

**代码仓库位置：** `ZijianZhang22/Graphreasoning_agent` 分支 `feature/docagent-task1-runpod-qwen3-8b` 的 `docagent_task1_runpod/`；祥瑞原项目中 Task 1 正式实现目录是 `DocAgent/experiments/case_studies/`。我们提交的 `Task1_Submission/` 是经过整理的交付包，前者是运行脚本目录，后者是原始实现目录，不要混淆。
