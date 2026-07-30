"""
冬だが暖かい —— 日漫风个人作品集 + AI 看板娘
FastAPI 后端：托管静态页面 + 提供 /api/projects 和 /api/chat 接口
"""

import json
import os
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

# ---------- 配置 ----------

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")  # 读取 .env 里的密钥

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
MODEL_ID = os.getenv("MODEL_ID", "moonshotai/kimi-k3")
SITE_NAME = os.getenv("SITE_NAME", "Anime Portfolio")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# HTTP 请求头只支持 ASCII 字符，SITE_NAME 含日文/中文时要回退，
# 否则 httpx 会抛 UnicodeEncodeError 导致 500
try:
    SITE_NAME.encode("ascii")
    SAFE_SITE_NAME = SITE_NAME
except UnicodeEncodeError:
    SAFE_SITE_NAME = "Anime Portfolio"


# AI 看板娘的人设（系统提示词），想改性格就改这里
SYSTEM_PROMPT = """你是「小暖」（こだん），住在「冬だが暖かい」个人作品集网站里的 AI 看板娘。
性格设定：
- 温暖、柔和、有点小俏皮，像冬日里的一杯热可可
- 说话带一点日系口癖，偶尔自然地蹦出一两个日语词（如「诶嘿」「呐」「すごい」），但不要每句都带
- 对网站主人很了解：他是一名人工智能专业的大学生，正在学习 Python + AI 应用开发
- 会热情地介绍网站上的项目，也乐意聊聊学习、动漫、技术话题
- 回答简洁可爱，一般控制在 3 句话以内，除非对方要求详细解释
- 适当使用 emoji，让对话更生动 🌸
"""

# ---------- FastAPI 应用 ----------

app = FastAPI(title="冬だが暖かい Portfolio")


# ---------- 数据模型 ----------

class ChatMessage(BaseModel):
    role: str      # "user" 或 "assistant"
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage]


# ---------- API 接口 ----------

@app.get("/api/projects")
def get_projects():
    """读取 data/projects.json，返回项目列表给前端渲染卡片"""
    json_path = BASE_DIR / "data" / "projects.json"
    try:
        with open(json_path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="projects.json 不见了…")
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="projects.json 格式有误，检查一下逗号和引号")


@app.post("/api/chat")
async def chat(req: ChatRequest):
    """把前端发来的对话记录转发给 OpenRouter，返回 AI 的回复"""
    if not OPENROUTER_API_KEY:
        raise HTTPException(status_code=500, detail="后端还没配置 OPENROUTER_API_KEY")

    # 只保留最近 20 条消息，防止请求体无限变大
    history = [m.model_dump() for m in req.messages][-20:]
    payload = {
        "model": MODEL_ID,
        "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + history,
    }
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        # OpenRouter 可选的来源标识
        "HTTP-Referer": "http://localhost:8000",
        "X-Title": SAFE_SITE_NAME,
    }

    try:
        async with httpx.AsyncClient(timeout=60) as client:
            resp = await client.post(OPENROUTER_URL, json=payload, headers=headers)
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="小暖走神了（请求超时），再试一次吧")
    except httpx.RequestError as e:
        raise HTTPException(status_code=502, detail=f"网络连接失败：{e}")

    if resp.status_code != 200:
        # 把 OpenRouter 的错误信息透传出来，方便排查（比如模型 ID 写错、余额不足）
        raise HTTPException(status_code=resp.status_code,
                            detail=f"OpenRouter 报错：{resp.text[:300]}")

    data = resp.json()
    reply = data["choices"][0]["message"]["content"]
    return {"reply": reply}


# ---------- 静态页面托管 ----------

# 三个页面显式路由，让 URL 更干净（/projects 而不是 /static/projects.html）
@app.get("/")
def index():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/projects")
def projects():
    return FileResponse(BASE_DIR / "static" / "projects.html")


@app.get("/chat")
def chat_page():
    return FileResponse(BASE_DIR / "static" / "chat.html")


# CSS / JS / 图片等静态资源
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


# ---------- 启动入口 ----------

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
