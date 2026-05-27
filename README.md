# AsyncTool

> Evaluating the asynchronous function calling capability of LLM-based agents under multi-task scenarios.

AsyncTool is a benchmark for evaluating whether LLM-based agents can perform **asynchronous tool calling** in interactive multi-task environments. Unlike conventional tool-use benchmarks that usually assume immediate tool responses or single-task execution, AsyncTool introduces delayed tool feedback and requires agents to coordinate multiple tasks concurrently.

## Overview

In real-world agent systems, tool calls often take time to return. A capable agent should not simply wait idly for one tool result; instead, it should use that waiting time to make progress on other independent tasks, while still tracking dependencies and resuming the correct task when results become available.

AsyncTool focuses on this capability by simulating multi-task tool-use scenarios with delayed and potentially out-of-order tool feedback. It evaluates whether agents can:

- invoke the correct tools with valid arguments;
- track the state of multiple concurrent tasks;
- respect intra-task dependencies;
- switch tasks at the right time;
- complete all tasks efficiently under tool latency.

## Key Features

- **Asynchronous tool-use setting**: Models interact with tools whose responses are delayed rather than immediately available.
- **Multi-task scenarios**: Each instance contains multiple heterogeneous tasks that can be executed concurrently.
- **Dependency-aware execution**: Tool calls within each task may have strict ordering constraints.
- **Multi-level evaluation**: AsyncTool evaluates performance at the step, sub-task, and task levels.
- **Efficiency-oriented metrics**: The benchmark analyzes not only correctness, but also task interleaving and completion efficiency.

## Dataset

AsyncTool is constructed from validated single-task tool-use trajectories and expanded into asynchronous multi-task scenarios. The dataset covers different task quantities, task types, scenarios, and dependency structures, providing a testbed for studying temporal coordination in tool-using agents.

## Evaluation

AsyncTool evaluates agents from three perspectives:

1. **Step Level**: tool selection, call format, and parameter correctness.
2. **Sub-task Level**: whether each sub-task trajectory is completed correctly and whether the resulting environment state matches the ground truth.
3. **Task Level**: whether all subtasks in a multi-task instance are completed successfully.

The benchmark also includes efficiency metrics to measure how well agents interleave tasks while waiting for delayed tool responses.

## Findings

Experiments show that asynchronous multi-task tool use remains challenging for current LLM-based agents. Delayed tool feedback can cause performance degradation, especially when models prematurely continue a task before receiving the required tool result. Stronger agents are better at dependency tracking, task-state maintenance, and timely task switching.

## Code

Coming soon.

## Citation

```bibtex
@misc{shi2026asynctool,
  title        = {AsyncTool: Evaluating the Asynchronous Function Calling Capability under Multi-Task Scenarios},
  author       = {Shi, Kou and Zhang, Ziao and Huang, Shiting and Nie, Avery and Fang, Zhen and Wang, Qiuchen and Chen, Lin and Chen, Huaian and Chen, Zehui and Zhao, Feng},
  year         = {2026},
  note         = {Preprint}
}
```
