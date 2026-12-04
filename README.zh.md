# Agent 评测与训练正确性：精选

[English](README.md) ｜ 中文

一份简短、带个人观点的开源项目清单，聚焦我关注的两个方向：**AI Agent 评测**，以及**确保训练代码真正正确**。
每一项都写了它做得好的地方。标 ✅ 的是我在自己工作中实际用过的。

我看重的是：结果由环境判定而不是凭感觉，代码短到能读完，以及设计上容易发现“哪里错了”。


## Agent 评测：由环境判定成败

- **[SWE-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench)** — 用真实 GitHub issue 出题，靠运行仓库自带测试判分。“让环境执行来判定、不靠大模型打分”的标杆设计；Verified 子集的说明值得读，讲清了什么样的任务才可判分。
- **[sierra-research/tau-bench](https://github.com/sierra-research/tau-bench)** — 模拟用户 + 业务规则文档 + 数据库，按最终状态是否达标判分。pass^k 指标要求 k 次都成功，衡量的才是线上真正需要的可靠性。
- **[apple-aiml-research/ToolSandbox](https://github.com/apple-aiml-research/ToolSandbox)** — 有状态、多轮对话式的工具调用，工具之间存在隐含的状态依赖；按轨迹上的里程碑与雷区打分，而不只看最终答案。
- **[harbor-framework/terminal-bench-1](https://github.com/harbor-framework/terminal-bench-1)** — 在容器里完成终端任务，每题自带检查脚本。示范了如何把任务、环境和判分打包在一起，保证结果可复现。
- **[xlang-ai/OSWorld](https://github.com/xlang-ai/OSWorld)** — 在真实虚拟机里做开放任务，每题配一个判分脚本。成本高，但最接近电脑操作类 Agent 的真实使用场景。
- **[ServiceNow/BrowserGym](https://github.com/ServiceNow/BrowserGym)** — 用统一的 Gym 接口接入多个网页 Agent 基准，同一个 Agent 不改胶水代码就能横向对比。
- **[microsoft/TextWorld](https://github.com/microsoft/TextWorld)** ✅ — 程序生成的文字冒险游戏，胜负由环境确定性判定。研究 Agent 记忆与跨回合学习时，便宜又可控。

## 评测框架

- **[UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai)** — 英国 AI 安全研究所的评测框架：数据集、求解器、判分器可组合，工具在沙箱里执行，自带日志查看器，每条对话轨迹都能复查。
- **[EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)** — 可复现少样本评测的通用参照。也提醒人：提示格式和答案抽取方式对分数的影响，可能不亚于模型本身。

## 短小可读的 Agent

- **[SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)** — 约 100 行代码，只用 bash 一个工具，历史线性追加。是很强的基线，也说明了大量 Agent 脚手架其实可有可无。
- **[huggingface/smolagents](https://github.com/huggingface/smolagents)** — Agent 通过写代码来行动，而不是输出 JSON 工具调用；代码量小，一个下午能读完。
- **[openai/openai-agents-python](https://github.com/openai/openai-agents-python)** — 用很少的原语（Agent、交接、护栏、追踪）覆盖大部分多 Agent 工作流，不需要笨重的框架。
- **[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)** ✅ — 带持久记忆与技能的工具型 Agent。我在记忆策略对照实验里把它作为固定的 Agent 载体，除记忆机制外其他条件全部固定。
- **[modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)** — MCP 官方参考服务器。读几个就能最快理解“给模型用的好工具接口”长什么样。

## 从零训练，为了真正理解

- **[karpathy/nanoGPT](https://github.com/karpathy/nanoGPT)** — 模型和训练循环小到可以完整装进脑子。想知道预训练代码到底在做什么，这仍是最好的入门读物。
- **[karpathy/llm.c](https://github.com/karpathy/llm.c)** — 用纯 C/CUDA 训练 GPT-2，并与 PyTorch 参照实现逐项对数。是“如何用数值验证一次重新实现”的范本。
- **[karpathy/nanochat](https://github.com/karpathy/nanochat)** — 一个仓库走完全流程：分词器、预训练、中期训练、SFT、强化学习到聊天界面，预算很低。
- **[huggingface/picotron](https://github.com/huggingface/picotron)** ✅ — 用可读的代码实现 4D 并行（数据、张量、流水线、上下文）。我逐一把各并行方式与单进程训练做数值对照，找到 4 个正确性问题并提交了修复（#44–#48）。
- **[huggingface/nanotron](https://github.com/huggingface/nanotron)** — picotron 偏生产的“兄长”：思路相同，多了 checkpoint、配置体系和性能优化。

## 大规模训练与后训练

- **[pytorch/torchtitan](https://github.com/pytorch/torchtitan)** — PyTorch 原生、可组合的 FSDP2、张量、流水线与上下文并行。想看这些并行方式在当前 PyTorch 里如何组合，看这里。
- **[NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM)** — 张量并行与流水线并行的参考实现，业界大量工作建立在它之上。
- **[huggingface/trl](https://github.com/huggingface/trl)** — SFT、DPO、GRPO 等后训练方法，用一致的 Trainer 接口封装。
- **[verl-project/verl](https://github.com/verl-project/verl)** — 大规模强化学习后训练框架，把采样引擎和训练引擎分开，各自采用适合的并行方式。

## 知道何时不该信模型

- **[aangelopoulos/conformal-prediction](https://github.com/aangelopoulos/conformal-prediction)** — 用真实数据讲共形预测的短小可运行教程：把模型分数变成有错误率保证的决策。可与同一批作者的 Learn-then-Test 一起读，我在错误预算下选门槛时用的就是 Learn-then-Test。
- **[gpu-mode/lectures](https://github.com/gpu-mode/lectures)** — 社区讲座，覆盖 CUDA、Triton 与性能优化。从“会训练模型”走到“知道这个算子为什么慢”的最平缓路线。

---

维护者：[Irving Qiu](https://github.com/mercurybits)。欢迎通过 issue 推荐项目。
