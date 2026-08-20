# 工作流交接契约

## 统一项目状态

```yaml
project_name: ""
version: "v0.1"
current_stage: "intake|planning|outline|image|video_prompt|video|edit"
approved_stage: "none|planning|outline|image|video_prompt|video|edit"
source_outline_version: "v0.x|【待确认】"
image_substatus: "keyframe_plan|awaiting_review|generating|qa|handoff_ready|【待确认】"
video_prompt_substatus: "strategy|draft|awaiting_review|ready|【待确认】"
edit_substatus: "advice|awaiting_review|ready_for_editor|final_check|【待确认】"
target_duration: ""
aspect_ratio: ""
audience: ""
core_proposition: ""
source_facts: []
available_assets: []
locked_decisions: []
open_questions: []
next_gate: ""
```

## 统一确认门

```yaml
gate:
  node_id: "N0|N1|N2|N3|N4|N5|N6"
  current_stage: ""
  input_version: ""
  output_version: ""
  status: "awaiting_confirmation|confirmed|revision_requested|blocked"
  confirmation_required: true
  confirmation_prompt: ""
  confirmed_by: "【待确认】"
  confirmed_at: "【待确认】"
  next_stage: ""
```

`confirmed` 只能由用户或项目负责人明确确认产生。模型不能自行填写 `confirmed_by`、`confirmed_at` 或升级 `approved_stage`。

## 版本规则

使用 `v0.1`、`v0.2` 等版本。修改已经确认的内容时，提升版本号，记录变更摘要，列出受影响的下游节点，并将确认门恢复为 `awaiting_confirmation`。

## 缺口规则

- `【待确认】`：事实、选择或规格未知；
- `【素材待补】`：应该存在但尚未提供的文件、音频、图片或视频；
- `blocked`：缺口使当前节点无法安全交付，必须先补充或选择替代方案。

不要用占位内容伪装已完成的素材、数据或质检。
