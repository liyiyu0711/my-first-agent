from agent.core import run_agent

test_cases = [
    {"input": "现在几点了？", "expected_tool": "get_current_time"},
    {"input": "告诉我当前时间", "expected_tool": "get_current_time"},
    {"input": "今天几号？", "expected_tool": "get_current_time"},
    {"input": "现在是几点？", "expected_tool": "get_current_time"},
    
    {"input": "3 + 5 等于多少？", "expected_tool": "calculate"},
    {"input": "10 除以 2 等于几？", "expected_tool": "calculate"},
    {"input": "1 + 1 等于几？", "expected_tool": "calculate"},  
    {"input": "7 减 3 等于多少？", "expected_tool": "calculate"},
    {"input": "2 的 3 次方是多少？", "expected_tool": "calculate"},
    {"input": "5 减 3 等于多少？", "expected_tool": "calculate"},
    {"input": "12 除以 4 等于几？", "expected_tool": "calculate"},
    {"input": "100 乘以 0.5 等于多少？", "expected_tool": "calculate"},
    
    {"input": "请重复我说的话：你好世界", "expected_tool": "echo"},
    {"input": "请 echo：测试", "expected_tool": "echo"},
    {"input": "请 echo：Agent 测试", "expected_tool": "echo"},
    
    # 边界/混合场景
    {"input": "10 除以 0 等于多少？", "expected_tool": "calculate"},   
    {"input": "先告诉我时间，再算一下 5+3", "expected_tool": None},
    {"input": "你好，今天天气怎么样？", "expected_tool": None},
    {"input": "帮我算一下 (3+5)*2", "expected_tool": "calculate"},
    {"input": "现在几点，然后告诉我 2+2 等于几？", "expected_tool": None},
]

def run_all_tests():
    """遍历所有测试用例，打印结果"""
    print("开始运行测试用例...")
    
    passed = 0
    failed = 0
    
    for idx, case in enumerate(test_cases, 1):
        user_input = case["input"]
        expected = case["expected_tool"]
        
        print(f"测试 {idx}: {user_input}")
        print(f"   期望工具: {expected}")
        
        try:
            result = run_agent(user_input)
            
            if expected and "TOOL:" in result:
                print(f"    失败：返回了未解析的 TOOL 指令")
                failed += 1
            else:
                print(f"    通过")
                passed += 1
        except Exception as e:
            print(f"    异常: {e}")
            failed += 1

    print(f" 测试完成：通过 {passed} 个，失败 {failed} 个")
    

if __name__ == "__main__":
    run_all_tests()