"""Single source for README.md (English) and README.zh.md (Chinese).

Run: python3 picks.py
Each entry: repo, English note, Chinese note, used (True only if I used it in my own work).
"""
from pathlib import Path

GROUPS = [
    ("Agent evaluation: success checked by the environment", "Agent 评测：由环境判定成败", [
        ("SWE-bench/SWE-bench",
         "Real GitHub issues, graded by running the repository's own tests. The reference design for execution-based evaluation instead of an LLM judge; read the Verified subset notes on what makes a task gradable.",
         "用真实 GitHub issue 出题，靠运行仓库自带测试判分。“让环境执行来判定、不靠大模型打分”的标杆设计；Verified 子集的说明值得读，讲清了什么样的任务才可判分。", False),
        ("sierra-research/tau-bench",
         "A simulated user, a policy document and a database whose final state is compared with the goal. Its pass^k metric asks whether an agent succeeds on every one of k tries, which is what reliability means in production.",
         "模拟用户 + 业务规则文档 + 数据库，按最终状态是否达标判分。pass^k 指标要求 k 次都成功，衡量的才是线上真正需要的可靠性。", False),
        ("apple-aiml-research/ToolSandbox",
         "Stateful, conversational tool use with implicit state dependencies, scored by milestones and minefields along the trajectory, not only the final answer.",
         "有状态、多轮对话式的工具调用，工具之间存在隐含的状态依赖；按轨迹上的里程碑与雷区打分，而不只看最终答案。", False),
        ("harbor-framework/terminal-bench-1",
         "Terminal tasks in containers, each with its own test script. Shows how to package a task, its environment and its checker together so results are reproducible.",
         "在容器里完成终端任务，每题自带检查脚本。示范了如何把任务、环境和判分打包在一起，保证结果可复现。", False),
        ("xlang-ai/OSWorld",
         "Open-ended tasks in real virtual machines with a per-task evaluation script. Expensive, but the closest to how computer-use agents are actually deployed.",
         "在真实虚拟机里做开放任务，每题配一个判分脚本。成本高，但最接近电脑操作类 Agent 的真实使用场景。", False),
        ("ServiceNow/BrowserGym",
         "One Gym interface over many web-agent benchmarks, so an agent can be compared across them without rewriting glue code.",
         "用统一的 Gym 接口接入多个网页 Agent 基准，同一个 Agent 不改胶水代码就能横向对比。", False),
        ("microsoft/TextWorld",
         "Procedurally generated text games with a deterministic win condition: cheap, controllable environments for studying agent memory and learning across episodes.",
         "程序生成的文字冒险游戏，胜负由环境确定性判定。研究 Agent 记忆与跨回合学习时，便宜又可控。", True),
    ]),
    ("Evaluation frameworks", "评测框架", [
        ("UKGovernmentBEIS/inspect_ai",
         "The UK AI Security Institute's framework: datasets, solvers and scorers as composable parts, sandboxed tool execution, and a log viewer that makes every transcript inspectable.",
         "英国 AI 安全研究所的评测框架：数据集、求解器、判分器可组合，工具在沙箱里执行，自带日志查看器，每条对话轨迹都能复查。", False),
        ("EleutherAI/lm-evaluation-harness",
         "The common reference for reproducible few-shot evaluation. A good reminder that prompt format and answer extraction can move scores as much as the model does.",
         "可复现少样本评测的通用参照。也提醒人：提示格式和答案抽取方式对分数的影响，可能不亚于模型本身。", False),
    ]),
    ("Small, readable agents", "短小可读的 Agent", [
        ("SWE-agent/mini-swe-agent",
         "About 100 lines, bash as the only tool, a linear history. A strong baseline that shows how much agent scaffolding is unnecessary.",
         "约 100 行代码，只用 bash 一个工具，历史线性追加。是很强的基线，也说明了大量 Agent 脚手架其实可有可无。", False),
        ("huggingface/smolagents",
         "Agents that act by writing code instead of JSON tool calls; small enough to read in an afternoon.",
         "Agent 通过写代码来行动，而不是输出 JSON 工具调用；代码量小，一个下午能读完。", False),
        ("openai/openai-agents-python",
         "A minimal set of primitives (agents, handoffs, guardrails, tracing) that covers most multi-agent workflows without a heavy framework.",
         "用很少的原语（Agent、交接、护栏、追踪）覆盖大部分多 Agent 工作流，不需要笨重的框架。", False),
        ("NousResearch/hermes-agent",
         "A tool-using agent with persistent memory and skills. I used it as the fixed agent in a controlled study of memory strategies, where everything except the memory mechanism was held constant.",
         "带持久记忆与技能的工具型 Agent。我在记忆策略对照实验里把它作为固定的 Agent 载体，除记忆机制外其他条件全部固定。", True),
        ("modelcontextprotocol/servers",
         "Reference MCP servers. Reading a few of them is the fastest way to see what a good tool interface for a model looks like.",
         "MCP 官方参考服务器。读几个就能最快理解“给模型用的好工具接口”长什么样。", False),
    ]),
    ("Training from scratch, to understand it", "从零训练，为了真正理解", [
        ("karpathy/nanoGPT",
         "A GPT model and training loop small enough to hold in your head. Still the best first read on what pre-training code actually does.",
         "模型和训练循环小到可以完整装进脑子。想知道预训练代码到底在做什么，这仍是最好的入门读物。", False),
        ("karpathy/llm.c",
         "GPT-2 training in plain C/CUDA, checked against a PyTorch reference. A model of how to verify a reimplementation numerically.",
         "用纯 C/CUDA 训练 GPT-2，并与 PyTorch 参照实现逐项对数。是“如何用数值验证一次重新实现”的范本。", False),
        ("karpathy/nanochat",
         "The whole pipeline in one repo: tokenizer, pre-training, mid-training, SFT, RL and a chat UI, on a small budget.",
         "一个仓库走完全流程：分词器、预训练、中期训练、SFT、强化学习到聊天界面，预算很低。", False),
        ("huggingface/picotron",
         "4D parallelism (data, tensor, pipeline, context) in readable code. I checked each strategy against single-process training, found four correctness bugs and sent fixes (#44–#48).",
         "用可读的代码实现 4D 并行（数据、张量、流水线、上下文）。我逐一把各并行方式与单进程训练做数值对照，找到 4 个正确性问题并提交了修复（#44–#48）。", True),
        ("huggingface/nanotron",
         "picotron's production-leaning sibling: the same ideas with checkpointing, configs and performance work.",
         "picotron 偏生产的“兄长”：思路相同，多了 checkpoint、配置体系和性能优化。", False),
    ]),
    ("Training at scale and post-training", "大规模训练与后训练", [
        ("pytorch/torchtitan",
         "PyTorch-native, composable FSDP2, tensor, pipeline and context parallelism. Where to see how the pieces combine in current PyTorch.",
         "PyTorch 原生、可组合的 FSDP2、张量、流水线与上下文并行。想看这些并行方式在当前 PyTorch 里如何组合，看这里。", False),
        ("NVIDIA/Megatron-LM",
         "The reference implementation of tensor and pipeline parallelism that much of the field builds on.",
         "张量并行与流水线并行的参考实现，业界大量工作建立在它之上。", False),
        ("huggingface/trl",
         "SFT, DPO, GRPO and other post-training methods behind one consistent trainer API.",
         "SFT、DPO、GRPO 等后训练方法，用一致的 Trainer 接口封装。", False),
        ("verl-project/verl",
         "Reinforcement-learning post-training at scale, separating the rollout and training engines so each can use its own parallelism.",
         "大规模强化学习后训练框架，把采样引擎和训练引擎分开，各自采用适合的并行方式。", False),
    ]),
    ("Knowing when not to trust a model", "知道何时不该信模型", [
        ("aangelopoulos/conformal-prediction",
         "Short, runnable notebooks on conformal prediction with real data: turning model scores into decisions with error guarantees. Pairs well with the authors' Learn-then-Test work, which I used to pick thresholds under an error budget.",
         "用真实数据讲共形预测的短小可运行教程：把模型分数变成有错误率保证的决策。可与同一批作者的 Learn-then-Test 一起读，我在错误预算下选门槛时用的就是 Learn-then-Test。", False),
        ("gpu-mode/lectures",
         "Community lectures on CUDA, Triton and performance work. The gentlest path from \"I train models\" to \"I know why this kernel is slow\".",
         "社区讲座，覆盖 CUDA、Triton 与性能优化。从“会训练模型”走到“知道这个算子为什么慢”的最平缓路线。", False),
    ]),
]

INTRO_EN = """# Agent evaluation and training correctness: picks

English ｜ [中文](README.zh.md)

A short, opinionated list of open-source projects I think are well designed, in the two areas I work on:
**evaluating AI agents** and **making sure training code is actually correct**. Each entry says what it does
well. Entries marked ✅ are ones I have used in my own work.

What I look for: results checked by an environment rather than by opinion, code small enough to read,
and designs that make it easy to tell when something is wrong.
"""
INTRO_ZH = """# Agent 评测与训练正确性：精选

[English](README.md) ｜ 中文

一份简短、带个人观点的开源项目清单，聚焦我关注的两个方向：**AI Agent 评测**，以及**确保训练代码真正正确**。
每一项都写了它做得好的地方。标 ✅ 的是我在自己工作中实际用过的。

我看重的是：结果由环境判定而不是凭感觉，代码短到能读完，以及设计上容易发现“哪里错了”。
"""
OUTRO_EN = "\n---\n\nMaintained by [Irving Qiu](https://github.com/mercurybits). Suggestions are welcome as issues.\n"
OUTRO_ZH = "\n---\n\n维护者：[Irving Qiu](https://github.com/mercurybits)。欢迎通过 issue 推荐项目。\n"


def render(lang):
    out = [INTRO_EN if lang == "en" else INTRO_ZH]
    for en, zh, items in GROUPS:
        out.append(f"\n## {en if lang == 'en' else zh}\n")
        for repo, note_en, note_zh, used in items:
            mark = " ✅" if used else ""
            note = note_en if lang == "en" else note_zh
            out.append(f"- **[{repo}](https://github.com/{repo})**{mark} — {note}")
    out.append(OUTRO_EN if lang == "en" else OUTRO_ZH)
    return "\n".join(out)


if __name__ == "__main__":
    here = Path(__file__).parent
    (here / "README.md").write_text(render("en"))
    (here / "README.zh.md").write_text(render("zh"))
    n = sum(len(g[2]) for g in GROUPS)
    print(f"{n} projects in {len(GROUPS)} groups")
