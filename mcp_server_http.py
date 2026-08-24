import datetime
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="My Agent MCP Server")

# 定义请求和响应模型
class CalculateRequest(BaseModel):
    a: float
    b: float
    operator: str

class EchoRequest(BaseModel):
    text: str

# 工具1：获取当前时间
@app.get("/tools/get_current_time")
async def get_current_time():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return {"result": now}

# 工具2：回显文本
@app.post("/tools/echo")
async def echo(req: EchoRequest):
    return {"result": req.text}

# 工具3：数学计算
@app.post("/tools/calculate")
async def calculate(req: CalculateRequest):
    a = req.a
    b = req.b
    op = req.operator
    
    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            return {"error": "除数不能为0"}
        result = a / b
    else:
        return {"error": f"不支持的运算符: {op}"}
    
    return {"result": result}

# 工具列表接口
@app.get("/tools")
async def list_tools():
    return {
        "tools": [
            {"name": "get_current_time", "description": "获取当前日期和时间"},
            {"name": "echo", "description": "返回用户输入的原始文本"},
            {"name": "calculate", "description": "执行简单的数学运算"}
        ]
    }