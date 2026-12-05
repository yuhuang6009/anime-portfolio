# 冬だが暖かい · 作品集（独立版）

日系动画风格的个人作品集：首页、项目卡片，以及和看板娘「小暖」聊天的 Galgame 风格页面。
本仓库是**独立可运行的版本**，界面与数据已从单仓库
[`yuhuang6009/warm-even-in-winter`](https://github.com/yuhuang6009/warm-even-in-winter)
的 `server/static/portfolio` 同步；完整网站（前端 SPA + 后端 + Workbench + AI Lab）请优先使用单仓库。

## 页面与接口

| 路径 | 说明 |
| --- | --- |
| `/` | 首页（手绘水彩风格 + 看板娘插画） |
| `/projects` | 项目卡片（由 `data/projects.json` 提供） |
| `/chat` | 和小暖聊天（OpenRouter） |
| `GET /api/projects` | 项目列表 |
| `POST /api/chat` | 聊天接口 |

> 单仓库整合版使用 `/portfolio`、`/projects`、`/chat` 与 `/api/chat/xiaonuan`；
> 本独立版保留根路径与 `/api/chat`，前端已适配。

## 启动

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt

# 配置密钥
# 复制 .env，填入 OPENROUTER_API_KEY（可选 MODEL_ID）
python main.py
```

打开 <http://127.0.0.1:8000>。

## 密钥与数据

| 变量 | 说明 |
| --- | --- |
| `OPENROUTER_API_KEY` | 小暖聊天使用的 OpenRouter Key |
| `MODEL_ID` | 可选，默认 `moonshotai/kimi-k3` |

- `.env` 不入库。
- `data/projects.json` 可手动维护，或用 `update_projects.py` 从 GitHub 同步。
- 静态资源在 `static/`，页面由 FastAPI 直接托管。

## 同步说明

本仓库是历史独立版；最新界面、项目数据与聊天实现以单仓库 `server/static/portfolio` 为准。
如需更新，请从单仓库复制 `static/portfolio`、`static/css/portfolio.css`、`static/js/portfolio/`
与 `data/projects.json`，再把路由适配回本仓库的根路径。
