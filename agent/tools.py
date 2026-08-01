from datetime import datetime

def get_current_time() -> str:
    """获取当前时间"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def calculate(a:float,b:float,op:str) -> float:
    """"执行简单的浮点数数学运算"""
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ZeroDivisionError("除数不能为 0")
        else:
            return a / b

def echo(message:str) -> str:
    """返回输入的消息"""
    return message

