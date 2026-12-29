# 📋 CPT Meeting Hub（Meeting Minutes + Action Items）

CPT Training 团队的会议跟进小工具：**会议记录存档 + 各部门 Action Items 追踪**，一个链接，永远最新。

作者：**Emily How**（[GitHub @aiyuning123](https://github.com/aiyuning123)）· 与 Claude 一起设计和开发

---

## 💡 为什么做这个

开完会，记录散落在不同人手上；Action Items 每一轮都要人手更新、重新发 PDF；谁负责什么、什么时候到期，常常下次开会才发现没做。

## 🔁 流程

1. **开会**：用 Granola 记录会议。
2. **整理**：Claude 读取会议记录，自动更新 Action Items：新的加进去、做完的打勾、改期的更新、延续的不重复。
3. **跟进**：所有人打开同一个链接查看。

## 🧭 两个页面

| 页面 | 内容 |
|---|---|
| ① Meeting Minutes | 所有会议记录 PDF 按日期排列；可拖文件或整个文件夹上传（PDF / Word，Word 自动转 PDF）；页面内直接打开或下载 |
| ② Action Items | 按部门分区（Sales · Marketing · Operation · Event & Trainer · Director）；先列待完成，下面是已完成历史；Due Date 可选日期或 Pending / In progress / TBC；过期标红、3 天内到期标黄；按部门下载 PDF |

右上角可切换显示模式：System / Light / Dark。

## 🔐 权限

| 角色 | 可以做什么 |
|---|---|
| Owner / Editor | 打勾、改 Due Date、新增事项、上传会议记录 |
| Viewer | 查看、按名字筛选、下载自己部门的 PDF |

## ⚙️ 技术说明

- 单一文件 `index.html`，发布为 **Claude Artifact** 运行。
- `cpt-mark.png`：页面用的 logo 图（在 Claude 里以 artifact asset 载入）。
- 资料（事项、会议记录）存在 Artifact 的共享数据库与文件存储里，用到的能力：`db`、`assets`、`user`、`downloads`。
- **注意**：直接在 GitHub Pages 打开不会有资料，必须在 claude.ai 上运行。这个 repo 用来保存代码和版本记录。

## 🗓️ 版本记录

- **2026-12-15** v1：部门 Action Items 追踪、Due Date 下拉、颜色提醒、PDF 下载
- **2026-12-15** v2：完成事项永久保留为各部门历史记录
- **2026-12-15** v3：新增 ① Meeting Minutes 目录（拖文件/文件夹上传、Word 自动转 PDF）；Action Items 先列待完成；PDF 按部门下载
- **2026-12-16** v3.1：会议记录 PDF 改为页面内打开，新增下载按钮
- **2026-12-16** v3.2：新增显示模式切换（跟随系统 / 浅色 / 深色）
- **2026-12-16** v3.3：修好显示模式切换（System 跟随电脑设定），标题改为 CPT Meeting Hub
- **2026-12-16** v3.4：加入 CPT Development logo 与品牌配色（蓝 → 浅蓝 → 青柠渐变）
- **2026-12-16** v3.5：手机上不能下载文件时，改为页面内预览 PDF（可长按保存图片）；只读者的打勾框变灰
- **2026-12-16** v3.6：更准确判断编辑权限，页面顶部显示「编辑模式 / 只读模式」
- **2026-12-16** v3.7：组织外访客按「下载 PDF」会改用 Google Drive 上各部门的 PDF；新增 tools/make_department_pdfs.py 生成各部门 PDF
- **2026-12-16** v3.8：链接预览封面图（thumb.png，带 CPT logo）
- **2026-12-16** v3.9：打开封面动画「Every dream needs a team」；编辑者可删除会议记录；查看者 / 评论者看不到编辑相关的提示和功能
- **2026-12-28** v4.0：同事可自己打勾（显示「待会议确认」），会后由编辑者按「会议已确认」移到历史；会议记录可连接 Google Doc（可编辑的工作文件）
- **2026-12-29** v4.2 — 一个「会议已确认（全部部门）」按钮，按两次确认，全部已勾事项一次移到历史
- v4.1：筛选按钮改为部门（Sales / Marketing / Operation / Event and Training / YJ Lim）；部门 PDF 显示「待会议确认」
