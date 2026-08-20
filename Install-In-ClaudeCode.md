# 在 Claude Code 中使用

本项目是 Codex 工作流包。它不依赖外部 API；如果需要在其他 Agent 环境使用，请确保该环境支持读取 `SKILL.md` 和相对路径下的 `references/`、`templates/` 资源。

## 目录复制

将整个项目目录复制到目标 Agent 的 Skills 目录，并保持以下结构：

```text
项目根目录/
├── skills/
│   ├── promo-video-workflow/
│   ├── promo-video-planning/
│   ├── promo-video-outline/
│   ├── generate-script-keyframes/
│   ├── crafting-libtv-video-prompts/
│   └── promo-video-editing/
└── references/
```

复制后先运行：

```bash
python3 scripts/validate_project.py
```

## 使用方式

从 `$promo-video-workflow` 开始。每完成一个节点，等待用户明确确认，再调用下一个 Skill。不要把“继续”当作隐含授权；使用版本号和节点号确认。

本包的最终剪辑 Skill 只提供人工剪辑建议，不调用剪辑软件或导出视频。
