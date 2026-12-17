# Blender 建模工作流 · Codex Skill

把参考图变成可复查的建模任务：先判断适合按尺寸建模还是从基础网格开始，再用同机位预览和测量结果验收。也可以只要下一步提示词、审核现有渲染，或在新对话中接续已有工程。

**[查看整合版 Skill](skills/blender-project-flow/SKILL.md)** · [对照原文 13 节](skills/blender-project-flow/references/原文13节执行细则.md) · [中文逐步提示词](skills/blender-project-flow/references/逐步提示词.md)

## 安装到 Codex

把下面这段发给 Codex：

```text
请用 $skill-installer 从以下 GitHub 子目录安装 blender-project-flow：
https://github.com/facai0527/blender-skill/tree/main/skills/blender-project-flow
```

也可以手动将整个 [blender-project-flow](skills/blender-project-flow) 文件夹放到 `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`）。保留子目录，不要只复制 SKILL.md。

这是工作流指令、模板和一个只读测量工具，不是 Blender 插件。只看教程或审图不用安装 Blender。实际建模需要可运行的 Blender；后台脚本可以独立工作，操作已打开的场景才需要已连接的 MCP。不会随本仓库安装第三方插件或生成服务。

## 从一句话开始

**从参考图开始** · 上传参考图后说：

> 用 $blender-project-flow 按这张图规划小岛。先分析机位、岛形和木屋位置，区分可测尺寸与估算项，先不要建模。

**审核预览** · 按顺序附上目标图和当前渲染：

> 只检查灰模轮廓和构图，列出最大三处差异及修正依据，不改工程。

**换对话继续** · 在同一作品目录中说：

> 读取项目的建模进度和预览，区分最后确认版与候选版，告诉我下一步该做什么。

## 工作流

| 对象 | 从哪里开始 | 如何验收 |
| --- | --- | --- |
| 道具、建筑、车辆 | 用正交图和已知尺寸整理 [parts.json](skills/blender-project-flow/assets/parts.example.json)，确认后逐件制作 | 尺寸、接口、装配、三角面与材质预算 |
| 角色、动物 | 清理基础网格，按需用 [joints.json](skills/blender-project-flow/assets/joints.example.json) 记录关节 | 轮廓、变形、权重、脚滑和循环接缝 |
| 混合场景 | 先锁定主机位与空间灰模，再按部件选方法 | 同机位对照，区分几何偏差和光照差异 |

每轮最多自动修正并复查三次。以低成本预览做检查，正式高质量渲染另行确认。通过[项目交接模板](skills/blender-project-flow/assets/建模进度.md)记录已确认版本、待处理项和下一步。

## 检查零件表与测量值

在仓库根目录用 Python 3 运行，不需要第三方依赖：

```bash
python skills/blender-project-flow/scripts/measure.py parts skills/blender-project-flow/assets/parts.example.json
python skills/blender-project-flow/scripts/measure.py proportion 120 400 144 400
python skills/blender-project-flow/scripts/measure.py density 500 1000 390 1000
```

示例数据都是虚构的。工具只检查给定数据，不读取 Blender 几何，也不从图片自动取数。比例和暗像素覆盖率不等于整体相似度。见[测量方法与适用条件](skills/blender-project-flow/references/测量约定.md)。

## 来源

根据 [Semichenko 的 Blender 教程](https://x.com/semichenkko/status/2125607927939551327)（[正文镜像](https://teapaw.org/semichenkko/article/2125607927939551327)）整理的中文 Codex 适配版，非官方发布。整合入口保留原文章节映射；示例数据、检查脚本与项目交接模板用于实际执行。
