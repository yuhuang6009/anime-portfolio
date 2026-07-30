# anime-portfolio
日漫风个人作品集 + AI 看板娘聊天机器人
# 冬だが暖かい 🌸

> 日漫风个人作品集 + AI 看板娘聊天机器人

![FastAPI](https://img.shields.io/badge/FastAPI-backend-009688) ![前端](https://img.shields.io/badge/HTML%2FCSS%2FJS-frontend-E8A04C) ![Kimi](https://img.shields.io/badge/Kimi%20K3-AI-F2A9A2)

## ✨ 功能

| 页面 | 说明 |
|---|---|
| 首页 | 手绘标题 + 简介 + 插画 |
| 项目页 | 萌系卡片墙，数据来自 `data/projects.json` |
| AI 聊天 | 对话框风格，AI 看板娘「小暖」 |

## 🚀 快速开始

```bash
# 第一次运行需要安装依赖
pip install -r requirements.txt

# 启动服务
python main.py
然后浏览器打开 http://127.0.0.1:8000

📁 文件结构
文件/文件夹	说明
main.py	FastAPI 后端
update_projects.py	GitHub 同步脚本
data/projects.json	项目数据
static/	前端（HTML/CSS/JS/图片）
🎨 常用修改
想改什么	去哪改
项目卡片	data/projects.json
插画	static/assets/character.png
AI 人设	main.py 顶部 SYSTEM_PROMPT
首页文案	static/index.html
| 配色 | `static/css/style.css` 顶部 `:root` |
🔌 API
接口	说明
/api/projects	获取项目列表
/api/chat	AI 聊天（POST）
