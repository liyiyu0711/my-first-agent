import requests
import json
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

    #2、进入循环
    while step < max_steps:
        step += 1

        #3、调用模型
        payload = {
            "model": "qwen2.5:7b",
            "messages":messages,
            "stream":False,
             "temperature": 0,
        }

        try:
            response = requests.post(OLLAMA_URL, json=payload)
            if response.status_code != 200:
                return f"模型调用失败：{response.status_code}"

            result = response.json()
            assistant_message = result["message"]["content"].strip()

            #4、把模型的回复加入消息历史
            messages.append({"role": "assistant", "content": assistant_message})

            #5、检查是否需要调用工具
            #简单规则：如果模型回复中包含 "TOOL:" 开头的行，就调用工具
            if assistant_message.startswith("TOOL:"):
                #解析工具名和参数
                #格式：TOOL：工具名|参数1|参数2|...
                parts = assistant_message[5:].split("|")
                tool_name = parts[0]
                tool_args = parts[1:]

                #执行工具
                tool_result = execute_tool(tool_name, tool_args)

                #把工具的结果加入消息历史
                messages.append({
                    "role": "user",
                    "content": f"工具执行结果：{tool_result}"
                })

                #6、继续循环，让模型根据工具的结果生成新的回复
                continue

            else:
                #模型没有要求调用工具，返回最终回答
                return assistant_message
            
        except Exception as e:
            return f"执行过程中发生错误：{str(e)}"
        
    return "达到最大步骤数，未能得到最终回答。"

def execute_tool(tool_name: str,args: list) -> str:
    """
    根据工具名和参数执行对应的工具函数
    """
    if tool_name == "get_current_time":
         return get_current_time()
    elif tool_name == "calculate":
        if len(args) >= 3:
            a = float(args[0])
            b = float(args[1])
            op = args[2]
            return str(calculate(a, b, op))
        else:
            return "calculate工具需要三个参数：a, b, op"
    elif tool_name == "echo":
        if len(args)>= 1:
            return echo(args[0])
        else:
            return "echo工具需要一个参数：message"
    else:
        return f"未知的工具名：{tool_name}"