# N5 视频生成节点

N5 是工作流中的执行节点，不是当前项目内置的生成 Skill。它承接 `$crafting-libtv-video-prompts` 的已确认提示词包，由用户或剪辑/生成团队在其选择的视频生成工具中执行。

## 输入

- 已确认的 `video_prompt` 版本；
- 原镜号、子镜号、关键帧编号和参考图 ID；
- 每条提示词的时长、画幅、开场状态、时间轴、终帧和避免项；
- `post_only_elements`、`edit_handles` 和风险项。

## 人工执行

外部执行者负责：

1. 按提示词和参考资产生成候选片段；
2. 以稳定 ID 保存文件，例如 `S05A-v01.mp4`；
3. 记录生成工具、模型/参数、日期和版本；
4. 标记 `可用`、`需重做`、`缺少参考图` 或 `待人工检查`；
5. 把片段清单和声音素材交回工作流。

本项目不会自动调用这些工具，也不会把文件存在视为 QA 通过。

## 交付登记

```yaml
current_stage: "video"
video_substatus: "awaiting_generation|generating_external|awaiting_review|confirmed"
source_prompt_version: "v0.x"
clip_manifest_version: "v0.x"
clips:
  - clip_id: "S05A-v01"
    source_shot: "5"
    subshot_id: "5A"
    prompt_version: "v0.2"
    duration: "00:04"
    aspect_ratio: "16:9"
    file_path: "【素材待补】"
    status: "待人工检查"
    generation_tool: "【待确认】"
    issues: []
open_questions: []
gate:
  node_id: "N5"
  status: "awaiting_confirmation"
  confirmation_required: true
  confirmation_prompt: "是否确认片段版本和可用性，进入 N6 剪辑建议？"
next_stage: "edit"
```

## 进入 N6 的门槛

只有以下内容已确认，才进入 `$promo-video-editing`：

- 每个必需子镜头都有候选片段或明确的缺口处理方案；
- 选中的片段 ID、版本和时长已登记；
- 需重做片段不会被误列为最终片段；
- 声音素材、旁白和版权/授权状态已列明；
- 用户明确确认 N5 片段清单。
