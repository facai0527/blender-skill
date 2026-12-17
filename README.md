# Blender 建模助手 · Codex Skill

**发一张参考图，说「这是一个建模项目」。** Codex 先检查 Blender、分析参考图，再把下一步要做的事情写成一条完整提示词。看完觉得合适，回复「执行」就行。你也可以先改提示词，或者把它复制给另一个对话。

[安装](#install) · [第一次使用](#start) · [三种模式](#modes) · [换对话继续](#resume) · [运行检查](#checks) · [查看 Skill](skills/blender-project-flow/SKILL.md)

<a id="install"></a>

## 安装

在 Codex 里发送：

```text
请用 $skill-installer 从下面的 GitHub 子目录安装 blender-project-flow：
https://github.com/facai0527/blender-skill/tree/main/skills/blender-project-flow
```

手动安装时，将整个 [blender-project-flow 文件夹](skills/blender-project-flow) 放到 `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`），保留子目录。已安装旧版时，先留好备份并检查本地修改，再更新同一目录，不要同时保留两份同名技能。

- **建模**需要 Blender。默认用后台 Python 脚本制作；只有操作已打开的工程时才需要已连接的 Blender MCP。
- **本地检查脚本**只依赖 Python 3 标准库。Skill 不安装 Blender、插件、第三方模型生成器，也不会自动上传参考图。
- **只想要提示词或审图**也可以使用，无须先运行 Blender。

安装后，在项目里用自然语言说明目标。如果没有选中本技能，可直接说「用 $blender-project-flow 分析这张图」。安装技能本身不改写个人全局设置。

<a id="start"></a>

## 第一次使用：以海岛为例

上传参考图，在准备保存工程的项目里发送：

> 这是一个建模项目。按图做一座小岛，先保留海岸线、木屋和码头的构图。

**首轮会做什么？**

1. **检查环境**：在全新后台进程验证 Blender 和 bpy，另查当前窗口的 MCP 是否可读。两项结果分开报告。
2. **分析参考**：识别主机位、岸线与建筑位置，区分图片能看出的比例和仍需确认的尺寸。
3. **制定计划**：决定哪些物件按尺寸拆件、哪些要用基础网格，记录初始计划。
4. **给出一张任务卡**：显示完整执行提示词、验收依据和停止条件。默认先停下，不改模型。

下面是任务卡的示例，不是已经执行过的建模结果：

> **S01-r1 · 确认构图与尺度**
>
> 目标：在建模前确认主机位和各区域的相对位置。

```text
以我上传的小岛全景为唯一构图依据。标出岛尖、左侧沙嘴、木屋中心、
码头和小船的位置，用画面宽高百分比表达。区分水线、泡沫和礁石。
给出两种可试的主机位，并说明哪条尺寸适合作为标尺。
输出构图表和未知项，先不创建几何，不改已有工程。
```

> **验收：** 岛形和留白有依据，估算值没有写成实测尺寸。
>
> **下一步：** 回复「执行」生成构图表，或说「修改提示词：这轮只看岸线」。

后续每步给出实际成果、预览或表格、差异、未解决项，以及下一张卡。回复「执行」仅执行当前已满足前置条件的卡。**查看参考图、生成计划不等于已制作模型。**

<a id="modes"></a>

## 三种模式

| 模式 | 可以这样说 | 什么时候停 |
| --- | --- | --- |
| **引导**（默认） | 这是建模项目，按这张参考图做。 | 每步给出完整提示词，等你确认执行。 |
| **教学** | 切到教学模式，解释为什么先锁定机位。 | 逐步解释原理、操作和看图方法，仍由你确认。 |
| **托管** | 托管到地形灰模，不做木屋和材质。 | 只在明确授权范围内推进；到终点、需选方案或遇阻时停下。 |

托管不是常驻后台服务。零件表确认、外部上传、收费服务和正式高质量渲染等，仍然需要相应的明确授权。

### 常用回复

| 你说 | Codex 做什么 |
| --- | --- |
| 执行 | 执行当前唯一有效的任务卡，不必复制整段提示词。 |
| 修改提示词：不要动机位 | 修订卡片，旧卡失效，不动模型。 |
| 重新分析 | 回看参考、核对假设和计划，不直接返工。 |
| 通过 | 只确认当前明确的版本，不启动下一步。 |
| 确认零件表，执行本件 | 确认数据，按当前卡制作指定零件。 |
| 选 B，执行下一步 | 有 A/B 候选时明确选择基线，再执行下一张卡。 |
| 只审核 / 只给提示词 | 给独立审核意见或可复制指令，不写工程。 |

## 不同对象，用不同方法

| 类型 | 制作方式 | 验收重点 |
| --- | --- | --- |
| 家具、机械、建筑、车辆 | 正交参考 → [零件表](skills/blender-project-flow/assets/parts.example.json) → 确认 → 单件建模 → 总装 | 长宽高、接口间隙、穿插、面数与材质预算 |
| 人物、动物 | 基础网格 → 清理和分件 → UV 与烘焙 → 按需用[关节表](skills/blender-project-flow/assets/joints.example.json)绑定 | 轮廓、权重、动作变形、脚滑与循环接缝 |
| 海岛、室内等混合场景 | 主机位与空间灰模 → 分件选择方法 → 材质灯光 | 留白、主次、遮挡和同机位效果 |

预览用于检查，不等于正式渲染。固定机位对比，每轮最多自动修正并复查三次。制作方自检不冒充独立评审。已有工程只处理约定范围，保留可回退版本。

<a id="resume"></a>

## 换一个对话继续

在**同一个项目目录**打开对话，发送：

> 继续这个建模项目。先告诉我上次通过的是哪一版，当前还需要我决定什么。

Codex 从项目文件和实际工程恢复进度，不需要访问之前的聊天。已确认版与最新候选版分开保存，过期任务卡不能直接执行。

| 项目文件 | 作用 |
| --- | --- |
| `AGENTS.md` | 项目长期约定，保留已有内容 |
| `project_plan.md` | 参考分工、制作路线、阶段和验收标准 |
| `project_state.json` | 当前模式、已确认版、候选版、待执行卡和纠错次数 |
| `prompt_history.md` | 每一版完整提示词及执行记录 |
| `review_log.md` | 实测数据、对照图、修正结果和用户决定 |

按需使用 `reference/`、`scripts/`、`models/`、`renders/`、`versions/`。老项目复用已有结构。参考图若只在临时附件中且已失效，需要重新提供。以上记录属于作品，**不要把个人素材或工程进度提交到技能仓库**。

<a id="checks"></a>

## 本地检查与排错

以下命令从仓库根目录运行。已安装用户也可以进入技能目录，去掉命令中的 `skills/blender-project-flow/` 前缀。

```bash
python -I -B skills/blender-project-flow/scripts/check_blender.py
```

检测不到 Blender 时可指定可信的可执行文件绝对路径，例如：

```powershell
python -I -B skills/blender-project-flow/scripts/check_blender.py --blender "D:\Blender 5.2\blender.exe"
```

- `cli: ok` 表示后台进程实际载入了 bpy 和干净场景。检查不打开或保存你的工程。
- `mcp: not_tested` 是该脚本的预期输出：脚本不能替代 Codex 对当前窗口的只读 MCP 检查。
- 如果只需要后台建模，MCP 不可用并不阻塞。若需要修改当前窗口里未保存的内容，应先连通 MCP 或确认使用已保存的副本。

**检查数据示例**（均为虚构值）：

```bash
python skills/blender-project-flow/scripts/measure.py parts skills/blender-project-flow/assets/parts.example.json
python skills/blender-project-flow/scripts/measure.py proportion 120 400 144 400
python skills/blender-project-flow/scripts/measure.py density 500 1000 390 1000
```

测量工具只检查输入数据，不从图像或网格自动取数。暗像素密度比不是整体相似度。

## 深入阅读

- [对话工作流与项目记录](skills/blender-project-flow/references/工作流与项目记录.md) · [项目记录模板](skills/blender-project-flow/assets/项目记录模板.md) · [状态 JSON](skills/blender-project-flow/assets/project_state.example.json)
- [原文 13 节执行细则](skills/blender-project-flow/references/原文13节执行细则.md) · [逐步提示词](skills/blender-project-flow/references/逐步提示词.md) · [测量与验收](skills/blender-project-flow/references/测量约定.md)

建模方法参考 [Semichenko 的 Blender 教程](https://x.com/semichenkko/status/2125607927939551327)（[正文镜像](https://teapaw.org/semichenkko/article/2125607927939551327)）。本仓库为非官方中文 Codex 适配版。预检脚本、对话模式、任务卡和跨会话记录是本项目增加的功能。
