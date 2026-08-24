import requests
import json
import time
import httpx
from agent.tools import get_current_time, calculate, echo

OLLAMA_URL = "http://localhost:11434/api/chat"

def run_agent(user_imput: str) -> str:
    """
    执行agent的主循环。
    参数：user_input: 用户输入的字符串
    返回：agent的最终回答
    """

    #1、初始化消息历史
    messages = [
        
        {"role": "system", "content": """你是一个有用的助手，可以调用工具来帮助用户。

当你需要获取当前时间时，你必须回复：
TOOL:get_current_time

当你需要做数学计算时，你必须回复：
TOOL:calculate|数字1|数字2|运算符

当你需要重复用户的话时，你必须回复：
TOOL:echo|文本
 注意：禁止使用任何其他方式回答时间相关的问题，否则用户将无法获得正确信息。

其他情况下，请直接回答用户的问题。"""},
        {"role": "user", "content" : user_imput}
    ]

    max_steps = 5 
    step = 0

  

def run_agent(user_input: str) -> str:
    # 1. 初始化
    messages = [
        {"role": "system", "content": "你是一个严格遵循指令的助手..."},
        {"role": "user", "content": user_input}
    ]
    
    trace = []                          # 记录运行轨迹
    max_steps = 5
    max_time_seconds = 30
    start_time = time.time()
    step = 0                            
    
    # 2. 开始循环
    while step < max_steps:
        # 检查超时
        if time.time() - start_time > max_time_seconds:
            return "任务超时，已自动终止。"
        
        step += 1
        
        # 3. 调用模型
        payload = {
            "model": "qwen2.5:7b",
            "messages": messages,
            "stream": False,
            "temperature": 0,
        }
        
        try:
            response = requests.post(OLLAMA_URL, json=payload)
            if response.status_code != 200:
                return f"模型调用失败：{response.status_code}"
            
            result = response.json()
            assistant_message = result["message"]["content"].strip()
            
            trace.append({
                "step": step,
                "type": "model_response",
                "content": assistant_message,
                "timestamp": time.time()
            })
            
            messages.append({"role": "assistant", "content": assistant_message})
            
            
            if assistant_message.startswith("TOOL:"):
                # 解析工具名和参数
                parts = assistant_message[5:].split("|")
                tool_name = parts[0]
                tool_args = parts[1:] if len(parts) > 1 else []
                
                # 执行工具
                tool_result = execute_tool(tool_name, tool_args)
                
                # 记录工具执行结果
                trace.append({
                    "step": step,
                    "type": "tool_result",
                    "tool": tool_name,
                    "result": tool_result,
                    "timestamp": time.time()
                })
                
                # 把工具结果加入消息历史
                messages.append({
                    "role": "user",
                    "content": f"工具执行结果：{tool_result}"
                })
                continue  # 继续下一轮循环
            
            else:
                # 返回前把 trace 打印出来或保存
                print("运行轨迹：")
                for t in trace:
                    print(f"  步骤 {t['step']}: {t['type']} - {t.get('content', t.get('result', ''))[:50]}")
                return assistant_message
        
        except Exception as e:
            return f"执行过程中发生错误：{str(e)}"
    
    return "达到最大步数限制，任务未完成。"


def execute_tool(tool_name: str,args: list) -> str:
    """
    通过HTTP调用MCP服务器上的工具。
    """
    mcp_url = "http://127.0.0.1:8000"

    try:
        if tool_name == "get_current_time":
            response = httpx.get(f"{mcp_url}/tools/get_current_time", timeout = 10)
            response.raise_for_status()
            return response.json()["result"]

        elif tool_name == "calculate":
            if len(args) < 3:
                return "calculate 工具需要三个参数：数字1, 数字2, 运算符"

            try:
                a = float(args[0])
                b = float(args[1])
                operator = args[2]
            except ValueError:
                return "calculate 工具的前两个参数必须是数字"

            payload = {"a": a, "b": b, "operator": operator}
            response = httpx.post(f"{mcp_url}/tools/calculate", json=payload, timeout = 10)
            response.raise_for_status()
            result = response.json()

            if "error" in result:
                return f"错误: {result['error']}"
            return str(result["result"])

        elif tool_name == "echo":
            if len(args) < 1:
                return "echo 工具需要一个参数：文本"
            payload = {"text": args[0]}
            response = httpx.post(f"{mcp_url}/tools/echo", json=payload, timeout = 10)
            response.raise_for_status()
            return response.json()["result"]

        else:
            return f"未知工具: {tool_name}"

    except httpx.ConnectError:
        return f"错误：无法连接到 MCP 服务器，请确保服务器正在运行。"
    except httpx.TimeoutError:
        return f"错误：请求 MCP 服务器超时，请检查网络连接。"
    except Exception as e:
        return f"HTTP 错误: 调用MCP工具时发生异常: {str(e)}"
    