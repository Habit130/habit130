<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/habit-header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/profile/habit-header-light.svg">
  <img src="assets/profile/habit-header-light.svg" alt="A hand-drawn companion figure beside the word habit, written in one stroke" width="720">
</picture>

English · [简体中文](README.zh-CN.md)

**Hi, I’m Habit.** I turn questions into small experiments, often with AI. My agents use [Habit098](https://github.com/Habit098).

### Two questions I’m exploring

- **[Chinese input on macOS](https://github.com/Habit130/squirrel)**<br>
  When I type `gongshi`, should 共识 (consensus) or 公式 (formula) come first? In a fork of [Rime/Squirrel](https://github.com/rime/squirrel), I’m testing a local language model that uses the preceding text to reorder suggestions with [librime-llm-rerank](https://github.com/Habit130/librime-llm-rerank).

- **Repository governance for coding agents**<br>
  If an agent changes one more line after a review, does the approval still hold? I’m building a tool to check that changes stay within the scope I set and that the code that lands matches what was reviewed.
