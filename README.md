# 宣传片人工确认工作流

这是一个面向企业宣传片、项目纪实片、品牌片和汇报片的分阶段工作流包。它把从想法到成片的工作拆成独立节点，每个节点只交付本阶段成果，并在末尾设置人工确认门；没有明确确认，不会自动进入下一阶段。

## 工作流

```mermaid
flowchart LR
  N0["N0 资料接收\n项目简报"] --> G0{"人工确认"}
  G0 --> N1["N1 策划\n核心命题与篇章"]
  N1 --> G1{"人工确认"}
  G1 --> N2["N2 大纲脚本\n七列表格"]
  N2 --> G2{"人工确认"}
  G2 --> N3["N3 关键帧\n子镜头与视觉 QA"]
  N3 --> G3{"人工确认"}
  G3 --> N4["N4 视频提示词\nLibTV 编排"]
  N4 --> G4{"人工确认"}
  G4 --> N5["N5 视频生成\n片段与声音"]
  N5 --> G5{"人工确认"}
  G5 --> N6["N6 剪辑建议\n时间线与质检"]
  N6 --> G6{"人工确认"}
  G6 --> D["人工剪辑与成片交付"]
```

## 节点说明

| 节点 | Skill | 主要交付 | 下一步确认内容 |
| --- | --- | --- | --- |
| N0 | [`promo-video-workflow`](skills/promo-video-workflow/SKILL.md) | 项目简报、事实表、素材表 | 对象、目标、受众、时长、画幅和事实边界 |
| N1 | [`promo-video-planning`](skills/promo-video-planning/SKILL.md) | 核心命题、叙事结构、篇章规划 | 主命题、篇章顺序、时间分配和素材策略 |
| N2 | [`promo-video-outline`](skills/promo-video-outline/SKILL.md) | 七列表格大纲脚本 | 镜头顺序、时间码、旁白、字幕和素材取舍 |
| N3 | [`generate-script-keyframes`](skills/generate-script-keyframes/SKILL.md) | 子镜头、关键帧、参考图绑定、QA | 拆分、连续性、关键帧和缺口 |
| N4 | [`crafting-libtv-video-prompts`](skills/crafting-libtv-video-prompts/SKILL.md) | 视频生成提示词和剪辑预留 | 参考资产职责、动作、终帧、后期边界 |
| N5 | 外部执行节点（见 [`video-generation-node.md`](references/video-generation-node.md)） | 片段清单、版本、声音状态 | 片段可用性、版本选择和素材完整性 |
| N6 | [`promo-video-editing`](skills/promo-video-editing/SKILL.md) | 时间线、节奏、声音、字幕和人工质检建议 | 是否交给剪辑师执行 |

## 人工确认规则

每个节点都必须返回：

- 当前节点和版本；
- 本节点交付物；
- 尚缺信息与风险；
- `gate.status: awaiting_confirmation`；
- 一句明确的确认问题。

推荐确认语句：

```text
确认进入下一步：N2 大纲脚本，采用 v0.2。
```

“继续”“看起来可以”“先做着”如果没有指明版本和下一节点，不视为确认。修改已确认内容时，产生新版本并回到对应节点重新确认。

## 目录结构

```text
.
├── .codex-plugin/plugin.json
├── assets/                         # 项目级共享素材入口
├── references/                     # 工作流契约与确认门说明
├── skills/                         # 六个阶段 Skill
├── scripts/                       # 项目级本地校验脚本
├── README.md
├── PROJECT_CHECKLIST.md
├── CONTRIBUTING.md
├── Install-In-ClaudeCode.md
└── LICENSE
```

## 检查

运行项目级检查：

```bash
python3 scripts/validate_project.py
```

该检查只读取本地文件，不调用网络、浏览器、剪辑软件或外部 API。它会检查插件清单、六个 Skill、人工确认门、关键阶段引用和模板占位符。

完整检查记录见 [`CHECK_REPORT.md`](CHECK_REPORT.md)，人工逐项验收见 [`PROJECT_CHECKLIST.md`](PROJECT_CHECKLIST.md)。

## 范围边界

关键帧 Skill 可以规划和生成静态视觉资产；视频提示词 Skill 只编写视频生成提示词；最终剪辑 Skill 只给人工剪辑建议。当前包不执行视频生成、剪辑、渲染或导出。
