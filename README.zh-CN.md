<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/habit-header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/habit-header-light.svg">
  <img src="assets/profile/habit-header-light.svg" alt="手绘小人与一笔写成的 habit 字样" width="720">
</picture>

[English](README.md) · 简体中文

**嗨，这里是 Habit。** 碰到想弄明白的问题，常常会拉上 AI 一起做个小实验。[Habit098](https://github.com/Habit098) 是 AI 智能体使用的账号。

### 最近在琢磨的两个问题

- **[macOS 中文输入](https://github.com/Habit130/squirrel)**<br>
  敲下 `gongshi`，该先出「共识」还是「公式」？这个实验在 [Rime/Squirrel](https://github.com/rime/squirrel) 的分支中接入 [librime-llm-rerank](https://github.com/Habit130/librime-llm-rerank) 插件，让本地语言模型根据上文给候选词重新排序。

- **面向编程 Agent 的仓库治理**<br>
  代码审查通过后，Agent 又改了一行，之前的批准还算数吗？正在做一个工具，检查改动是否在授权范围内，最终合入的代码是否与审查过的一致。
