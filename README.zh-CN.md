# AsyncTool

[English](README.md) | [中文](README.zh-CN.md)

AsyncTool 是一个用于评测 LLM Agent 在多任务场景下进行**异步函数调用**能力的 benchmark。

和传统工具调用评测不同，AsyncTool 不假设工具调用会立刻返回结果，而是模拟真实场景中的工具响应延迟。模型需要同时处理多个任务，在等待某个工具返回时推进其他可执行任务，并在结果返回后恢复正确的任务状态。

## 论文概览

论文将异步工具调用定义为：Agent 在等待工具响应期间，能够利用空闲时间推进其他任务，同时保持任务依赖、工具结果和上下文状态一致的能力。AsyncTool 用交互式多任务环境评测这一能力，每个任务内部可能存在严格的步骤依赖，不同任务之间则可以交错执行。

![数据构建流程](assets/images/figure-1-dataset-construction.png)

AsyncTool 基于经过验证的单任务工具调用轨迹构建。数据流程包括：原始数据收集与验证、步骤依赖增强、ground-truth 执行路径重建、人工轨迹校验，以及将单任务样本组合成异步多任务样本。

![异步多任务交互示例](assets/images/figure-2-async-interaction.png)

在评测过程中，模型会同时收到多个任务。当某个工具调用结果尚未返回时，模型应切换到其他独立任务；当结果可用后，再回到原任务继续执行依赖步骤。

![模型评测分数](assets/images/figure-3-model-scores.png)

论文从三个层级进行评测：步骤级工具调用正确性、子任务级完成情况，以及任务级端到端成功率。实验显示，异步设置会显著放大模型在依赖跟踪、任务状态维护和及时任务切换方面的问题。

![准确率与调度效率权衡](assets/images/figure-4-accuracy-efficiency-tradeoff.png)

AsyncTool 还引入了调度效率相关指标。论文结论表明，异步工具调用能力不等同于频繁切换任务；更强的模型需要在正确的时机切换任务，同时保持工具调用和任务状态的正确性。

## 仓库结构

```text
.
├── assets/images/                     # README 使用的静态图片
├── AsyncTool/                         # 源码、benchmark 数据、工具执行器和评测脚本
│   ├── data/bench/                    # benchmark 样例
│   ├── constants/func_doc/            # 工具/函数 schema
│   ├── constants/func_doc/README.md   # JSON Lines 格式说明
│   ├── handler/                       # API 和本地模型 handler
│   ├── executer/                      # 模拟工具执行环境
│   ├── runner.py                      # 主运行入口
│   └── evalResult.py                  # 结果计算入口
├── .gitattributes                     # 文本文件和行尾规范
├── .gitleaks.toml                     # synthetic benchmark 占位字段的定向 allowlist
├── LICENSE                            # MIT License
├── config_example.yaml                # 运行配置样例
├── pyproject.toml                     # uv 项目配置
├── .env.example                       # 环境变量样例
├── uv.lock                            # 用于复现依赖版本的锁文件
```

## 使用 uv 配置环境

如果本机没有 `uv`，先安装：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

创建环境并安装依赖：

```bash
uv sync
```

仓库包含 `uv.lock`，用于在不同机器上复现 benchmark 依赖版本。

如需手动进入虚拟环境：

```bash
source .venv/bin/activate
```

## API Key

复制环境变量模板：

```bash
cp .env.example .env
```

当前开源配置保留三类模型示例：

- 闭源官方 API：`Deepseek-V3.1`
- OpenRouter API：`deepseek/deepseek-chat-v3.1:free`
- 本地 vLLM：`Qwen/Qwen2.5-7B-Instruct`

远程模型会读取以下环境变量：

- `DEEPSEEK_API_KEY`
- `OPENROUTER_API_KEY`

模型配置位于 `AsyncTool/constants/model_config.py`。

## 闭源模型 API 示例

在 `.env` 中配置 DeepSeek API key：

```bash
DEEPSEEK_API_KEY=your_deepseek_api_key
```

在 `config.yaml` 中使用：

```yaml
runner:
  model_name: "Deepseek-V3.1"
  is_local: false
```

该配置位于 `MODEL_CONFIG_MAPPING_OFFICIAL`，会调用 DeepSeek 的 OpenAI-compatible API。

## OpenRouter API 示例

在 `.env` 中配置 OpenRouter API key：

```bash
OPENROUTER_API_KEY=your_openrouter_api_key
```

在 `config.yaml` 中使用：

```yaml
runner:
  model_name: "deepseek/deepseek-chat-v3.1:free"
  is_local: false
```

该配置位于 `OPENROUTER_MODEL_CONFIG_MAPPING`。

## 本地 vLLM 示例

在用于部署模型的环境中安装 vLLM：

```bash
uv pip install vllm
```

启动 OpenAI-compatible vLLM 服务：

```bash
vllm serve Qwen/Qwen2.5-7B-Instruct \
  --host 0.0.0.0 \
  --port 8000 \
  --dtype bfloat16
```

如果服务地址不是 `http://localhost:8000/v1`，在 `.env` 中设置：

```bash
VLLM_BASE_URL=http://your-host:8000/v1
```

在 `config.yaml` 中使用：

```yaml
runner:
  model_name: "Qwen/Qwen2.5-7B-Instruct"
  is_local: true
```

本地模型配置位于 `LOCAL_MODEL_CONFIG_MAPPING`，使用 OpenAI-compatible `/v1/completions` 接口。

## 快速开始

从样例配置创建运行配置：

```bash
cp config_example.yaml config.yaml
```

根据需要修改 `config.yaml`：

- `runner.model_name`：`AsyncTool/constants/model_config.py` 中定义的模型名称
- `runner.input_path`：benchmark 数据路径
- `runner.task_nums`：运行样本数，建议首次测试使用 `2`
- `runner.min_time` 和 `runner.max_time`：模拟工具延迟范围
- `runner.save_path_dir`：日志和结果输出目录

运行 benchmark：

```bash
uv run python AsyncTool/runner.py
```

## 结果计算

运行完成后，结果会保存在 `runner.save_path_dir` 下带时间戳的子目录中。模型相关历史文件会保存在 filesystem-safe 的模型目录中，例如 `deepseek_deepseek-chat-v3.1_free`。

计算结果时，显式传入带时间戳的 run 目录：

```bash
uv run python AsyncTool/evalResult.py --save-path results/bench_712/20260101_120000
```

评测会输出 CSV 和 JSON 汇总，包括函数调用准确率、参数准确率、任务完成情况和最终环境状态一致性等指标。

## 许可证

本项目使用 MIT License。详见 [LICENSE](LICENSE)。

## 引用

```bibtex
@misc{shi2026asynctool,
  title        = {AsyncTool: Evaluating the Asynchronous Function Calling Capability under Multi-Task Scenarios},
  author       = {Shi, Kou and Zhang, Ziao and Huang, Shiting and Nie, Avery and Fang, Zhen and Wang, Qiuchen and Chen, Lin and Chen, Huaian and Chen, Zehui and Zhao, Feng},
  year         = {2026},
  note         = {Preprint}
}
```
