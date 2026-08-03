# 冬だが暖かい 🌸

> 冬天很冷，但这里很暖。
> 日漫风个人作品集 + AI 看板娘聊天机器人

![tech](https://img.shields.io/badge/FastAPI-backend-009688) ![tech](https://img.shields.io/badge/HTML%2FCSS%2FJS-frontend-E8A04C) ![tech](https://img.shields.io/badge/Kimi%20K3-AI-F2A9A2)

## ✨ 功能

| 页面 | 地址 | 说明 |
|---|---|---|
| 首页 | `/` | 手绘大标题 + 日系简介 + 看板娘插画 |
| 项目页 | `/projects` | 萌系卡片墙，数据来自 `data/projects.json` |
| AI 聊天 | `/chat` | Galgame 对话框风格，AI 看板娘「小暖」陪你聊天 |

## 🚀 快速开始

```bash
# 1. 安装依赖（只需第一次）
pip install -r requirements.txt

# 2. 启动服务
python main.py
```

然后浏览器打开 **http://127.0.0.1:8000** 🎉

> 想停止服务：在运行窗口按 `Ctrl + C`。
> 改代码会自动重载（reload 模式），改完刷新页面即可。

## 📁 文件结构

```
anime-portfolio/
├── main.py              # FastAPI 后端（API + 静态页面托管）
├── update_projects.py   # 从 GitHub 自动同步项目列表
├── requirements.txt     # Python 依赖

├── .env                 # API 密钥（⚠️ 不要上传 GitHub！）
├── data/
│   └── projects.json    # 项目数据（改这里就能更新项目页）
└── static/
    ├── index.html       # 首页
    ├── projects.html    # 项目页
    ├── chat.html        # 聊天页
    ├── css/style.css    # 全部样式（配色变量在文件顶部 :root 里）
    ├── js/
    │   ├── main.js      # 背景漂浮装饰
    │   ├── projects.js  # 项目卡片渲染
    │   └── chat.js      # 聊天逻辑
    └── assets/
        ├── character.svg  # 占位图（自带）
        └── character.png  # ← 你的插画放这里（需自己生成）
```

## 🎨 三件事你肯定会想做

### 1. 换成你的通义万相插画

把生成的图片**重命名为 `character.png`**，放进 `static/assets/` 文件夹——完成！
首页和聊天页会**自动**使用它，不用改任何代码。
（原理：HTML 里写了 `onerror` 回退，找不到 png 才显示占位 svg）

### 2. 修改项目卡片

打开 `data/projects.json`，照着现有格式增删改：

```json
{
  "title": "项目名",
  "subtitle": "English Subtitle",
  "emoji": "🌸",
  "description": "一句话介绍你的项目",
  "tags": ["Python", "FastAPI"],
  "link": "https://github.com/你的仓库",
  "color": "amber"
}
```

- `color` 可选：`"amber"`（琥珀）/ `"pink"`（粉）/ `"cream"`（米）
- 改完**刷新页面**就生效，不用重启服务

### 2.5 或者：一键从 GitHub 同步 🔄

```bash
python update_projects.py
```

脚本会自动：拉取你的公开仓库 → 跳过 fork 和无描述的仓库 →
识别编程语言作为标签 → 备份旧文件（`projects.json.bak`）→ 写入新数据。
跑完刷新项目页即可看到，**不用重启服务**。

> 提示：GitHub API 未登录限额 60 次/小时，够日常用；
> 如需提额，在 `.env` 里加一行 `GITHUB_TOKEN=你的token`。


### 3. 修改 AI 人设 / 首页文案

- **AI 性格**：`main.py` 顶部的 `SYSTEM_PROMPT`，随便改（改完会自动重载）
- **首页简介**：`static/index.html` 里的 `hero-intro` 段落
- **配色**：`static/css/style.css` 顶部 `:root` 里的颜色变量

## 🔌 API 说明

| 接口 | 方法 | 说明 |
|---|---|---|
| `/api/projects` | GET | 返回项目列表 JSON |
| `/api/chat` | POST | 发送 `{"messages": [{"role": "user", "content": "..."}]}`，返回 `{"reply": "..."}` |

API Key 只存在后端 `.env` 里，前端永远接触不到，安全 ✅

## ❓ 常见问题

**Q: 聊天报错「OpenRouter 报错：…」？**
A: 检查 `.env` 里的 `OPENROUTER_API_KEY` 和 `MODEL_ID` 是否正确，以及 OpenRouter 账户余额。

**Q: 启动时报端口被占用？**
A: 改 `main.py` 最后一行的 `port=8000` 换成别的，比如 `8001`。

**Q: 字体加载慢？**
A: 字体走 fonts.loli.net 国内镜像；如果还是慢，系统会自动回退到本机字体，不影响使用。

---

© 2026 冬だが暖かい · made with ♥ and FastAPI

## 🖼️ 预览

<img width="2866" height="1550" alt="homepage" src="https://github.com/user-attachments/assets/c8603f6e-207b-4aac-8c8a-c8229eacbc6d" />
> 更多截图请查看 [`screenshots/`](screenshots/) 文件夹。
