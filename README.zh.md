# Vox Director Optimized

这是一个用于 Codex 的 Vox 风格纸片拼贴视频工作流 Skill，可以把一个选题或完整文案，逐步整理成可执行的视频项目。

它以口播为时间主轴：先确认文案和事实，再根据真实口播时长安排分镜；确认一个风格样片和一个动画样片后，再批量制作后续镜头。支持 Google Flow 完整分镜图转视频，也支持本地纸片分层动画。

## 主要能力

- 根据真实口播时间安排画面与字幕
- 每个镜头只表达一个核心观点和一个清晰动作
- 统一纸张材质、剪纸边缘、网点、配色和角色形象
- 支持 Google Flow 分镜图转视频
- 支持本地绿幕拆分与纸片分层动画
- 通过确认节点减少批量返工
- 不依赖 Atlas Cloud，也不依赖付费去背 API
- 不包含个人选题、素材、路径、账号或发布习惯

## 安装

### 方法一：使用 Git 克隆

```bash
git clone https://github.com/coder-Pipi/vox-director-optimized.git
cd vox-director-optimized
mkdir -p ~/.codex/skills
cp -R skills/vox-director-optimized ~/.codex/skills/
```

复制命令必须在进入仓库目录后执行。

### 方法二：下载 ZIP

1. 点击仓库页面右上方绿色的 **Code** 按钮。
2. 选择 **Download ZIP**。
3. 解压 `vox-director-optimized-main.zip`。
4. 找到里面的 `skills/vox-director-optimized`。
5. 把完整的 `vox-director-optimized` 文件夹复制到 `~/.codex/skills/`。
6. 重启 Codex。

> Skill 位于仓库的 `skills/` 二级目录。需要复制里面完整的
> `vox-director-optimized` 文件夹，不能只复制 `SKILL.md`，也不要把整个仓库目录直接当成 Skill。

安装后应当能够找到：

```text
~/.codex/skills/vox-director-optimized/SKILL.md
```

如果没有立即出现，可以重启 Codex。使用时可以直接说：

```text
使用 $vox-director-optimized，把我的选题制作成一个需要逐步确认的纸片拼贴视频项目。
```

这个仓库提供的是制作流程、提示词规则、确认机制和本地素材拆分工具。图片生成、配音、Google Flow、Remotion、HyperFrames、FFmpeg 或剪辑软件，只有在用户选定并且当前环境可用时才会使用。

## 隐私与上传

项目文件保存在用户自己选择的工作区。Skill 禁止使用 Atlas Cloud；如果选择 Google Flow 或其他云服务，必须提前列出将要上传的具体文件，并取得用户确认。

## 来源与许可

本项目是基于 [Alisa0808/vox-director](https://github.com/Alisa0808/vox-director) 思路改造的衍生工作流。

上游项目使用 MIT License：

> Copyright (c) 2026 Atlas Cloud

完整许可内容见 [LICENSE](LICENSE)。
