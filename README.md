# Agent evaluation and training correctness: picks

English ｜ [中文](README.zh.md)

A short, opinionated list of open-source projects I think are well designed, in the two areas I work on:
**evaluating AI agents** and **making sure training code is actually correct**. Each entry says what it does
well. Entries marked ✅ are ones I have used in my own work.

What I look for: results checked by an environment rather than by opinion, code small enough to read,
and designs that make it easy to tell when something is wrong.


## Agent evaluation: success checked by the environment

- **[SWE-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench)** — Real GitHub issues, graded by running the repository's own tests. The reference design for execution-based evaluation instead of an LLM judge; read the Verified subset notes on what makes a task gradable.
- **[sierra-research/tau-bench](https://github.com/sierra-research/tau-bench)** — A simulated user, a policy document and a database whose final state is compared with the goal. Its pass^k metric asks whether an agent succeeds on every one of k tries, which is what reliability means in production.
- **[apple-aiml-research/ToolSandbox](https://github.com/apple-aiml-research/ToolSandbox)** — Stateful, conversational tool use with implicit state dependencies, scored by milestones and minefields along the trajectory, not only the final answer.
- **[harbor-framework/terminal-bench-1](https://github.com/harbor-framework/terminal-bench-1)** — Terminal tasks in containers, each with its own test script. Shows how to package a task, its environment and its checker together so results are reproducible.
- **[xlang-ai/OSWorld](https://github.com/xlang-ai/OSWorld)** — Open-ended tasks in real virtual machines with a per-task evaluation script. Expensive, but the closest to how computer-use agents are actually deployed.
- **[ServiceNow/BrowserGym](https://github.com/ServiceNow/BrowserGym)** — One Gym interface over many web-agent benchmarks, so an agent can be compared across them without rewriting glue code.
- **[microsoft/TextWorld](https://github.com/microsoft/TextWorld)** ✅ — Procedurally generated text games with a deterministic win condition: cheap, controllable environments for studying agent memory and learning across episodes.

## Evaluation frameworks

- **[UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai)** — The UK AI Security Institute's framework: datasets, solvers and scorers as composable parts, sandboxed tool execution, and a log viewer that makes every transcript inspectable.
- **[EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)** — The common reference for reproducible few-shot evaluation. A good reminder that prompt format and answer extraction can move scores as much as the model does.

## Small, readable agents

- **[SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)** — About 100 lines, bash as the only tool, a linear history. A strong baseline that shows how much agent scaffolding is unnecessary.
- **[huggingface/smolagents](https://github.com/huggingface/smolagents)** — Agents that act by writing code instead of JSON tool calls; small enough to read in an afternoon.
- **[openai/openai-agents-python](https://github.com/openai/openai-agents-python)** — A minimal set of primitives (agents, handoffs, guardrails, tracing) that covers most multi-agent workflows without a heavy framework.
- **[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)** ✅ — A tool-using agent with persistent memory and skills. I used it as the fixed agent in a controlled study of memory strategies, where everything except the memory mechanism was held constant.
- **[modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)** — Reference MCP servers. Reading a few of them is the fastest way to see what a good tool interface for a model looks like.

## Training from scratch, to understand it

- **[karpathy/nanoGPT](https://github.com/karpathy/nanoGPT)** — A GPT model and training loop small enough to hold in your head. Still the best first read on what pre-training code actually does.
- **[karpathy/llm.c](https://github.com/karpathy/llm.c)** — GPT-2 training in plain C/CUDA, checked against a PyTorch reference. A model of how to verify a reimplementation numerically.
- **[karpathy/nanochat](https://github.com/karpathy/nanochat)** — The whole pipeline in one repo: tokenizer, pre-training, mid-training, SFT, RL and a chat UI, on a small budget.
- **[huggingface/picotron](https://github.com/huggingface/picotron)** ✅ — 4D parallelism (data, tensor, pipeline, context) in readable code. I checked each strategy against single-process training, found four correctness bugs and sent fixes (#44–#48).
- **[huggingface/nanotron](https://github.com/huggingface/nanotron)** — picotron's production-leaning sibling: the same ideas with checkpointing, configs and performance work.

## Training at scale and post-training

- **[pytorch/torchtitan](https://github.com/pytorch/torchtitan)** — PyTorch-native, composable FSDP2, tensor, pipeline and context parallelism. Where to see how the pieces combine in current PyTorch.
- **[NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM)** — The reference implementation of tensor and pipeline parallelism that much of the field builds on.
- **[huggingface/trl](https://github.com/huggingface/trl)** — SFT, DPO, GRPO and other post-training methods behind one consistent trainer API.
- **[verl-project/verl](https://github.com/verl-project/verl)** — Reinforcement-learning post-training at scale, separating the rollout and training engines so each can use its own parallelism.

## Knowing when not to trust a model

- **[aangelopoulos/conformal-prediction](https://github.com/aangelopoulos/conformal-prediction)** — Short, runnable notebooks on conformal prediction with real data: turning model scores into decisions with error guarantees. Pairs well with the authors' Learn-then-Test work, which I used to pick thresholds under an error budget.
- **[gpu-mode/lectures](https://github.com/gpu-mode/lectures)** — Community lectures on CUDA, Triton and performance work. The gentlest path from "I train models" to "I know why this kernel is slow".

---

Maintained by [Irving Qiu](https://github.com/mercurybits). Suggestions are welcome as issues.
