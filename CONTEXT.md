# habit130 GitHub Profile

## Repository responsibility

维护 Habit 的 GitHub 个人主页、简体中文译文与静态素材。
公开信息须经 habit 确认，复用素材须遵守许可及署名要求。
协作和验证说明见 [AGENTS.md](AGENTS.md)。

## Non-goals

- 不部署独立网站。
- 不默认引入动态生成、外部服务或定时更新。
- 不公开未经 habit 确认的个人信息。
- 内部协作记录和凭据不得进入个人主页。

## Related repositories

主页按以下顺序介绍两个公开项目。关联仓库只作为内容来源。
修改其他仓库的 description 须经 habit 明确批准，并由 issue 指定仓库、
字段与精确目标值。其他仓库的代码、设置及账号管理均在本仓库范围之外。

1. macOS 中文输入：
   [Habit130/squirrel](https://github.com/Habit130/squirrel) 是
   [Rime/Squirrel](https://github.com/rime/squirrel) 的分支，配合
   [Habit130/librime-llm-rerank](https://github.com/Habit130/librime-llm-rerank)
   插件，实验性地用本地语言模型根据上文为简体中文候选词重排序。
2. 计算机视觉科研实践：
   [Habit130/cv-research-practice](https://github.com/Habit130/cv-research-practice)
   以 ResNet-18 在 CIFAR-10 上的基线、移除跳跃连接和固定学习率三组实验为例，
   展示论文选读、复现、实验记录与对比、报告写作。

项目介绍以相应公开 README 为依据；文档描述不等于独立运行或性能验证。
展示关联项目不意味着原创上游软件、论文或模型。
父级 Projects 工作区基础设施不属于本仓库修改范围。

## Language

- GitHub Profile README: 根 `README.md` 为英文默认版，由 GitHub 在个人主页展示；
  `README.zh-CN.md` 为等价简体中文版，保留 English 项目与专业术语，双向切换。
- Public identity: 仅使用 Habit、已确认的兴趣驱动探索与 AI 辅助实践、精选项目，
  以及 habit 确认公开、交给 AI agent 使用的账号
  [Habit098](https://github.com/Habit098)；
  主页用一句话说明该账号的用途，不推断或公开职业、履历、联系方式或个人生活信息。
- Profile assets: `assets/profile/` 下的小人根据 habit 的原画重新绘制，
  与原创一笔 `habit` 字标组成自包含 SVG 页头，支持深浅色主题，浅色图兼作回退。
  签名起笔时，小人同步蓄力，摆臂跃起，在空中交替踢脚，落地后站回原位。
  整段动画仅播放一次，使用内嵌 CSS，不使用脚本、
  SMIL、外部字体或图片服务。减少动态效果或不支持动画时直接显示完成态。
