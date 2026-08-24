import httpx
import asyncio

async def main():
    base_url = "http://127.0.0.1:8000"
    
    async with httpx.AsyncClient() as client:
        # 1. 列出所有工具
        resp = await client.get(f"{base_url}/tools")
        tools = resp.json()
        print("可用的工具：")
        for tool in tools["tools"]:
            print(f"  - {tool['name']}: {tool['description']}")
        
        # 2. 测试 get_current_time
        resp = await client.get(f"{base_url}/tools/get_current_time")
        print(f"\n调用 get_current_time 结果：{resp.json()['result']}")
        
        # 3. 测试 calculate
        resp = await client.post(
            f"{base_url}/tools/calculate",
            json={"a": 10, "b": 5, "operator": "+"}
        )
        print(f"调用 calculate 10+5 结果：{resp.json()['result']}")
        
        # 4. 测试 echo
        resp = await client.post(
            f"{base_url}/tools/echo",
            json={"text": "你好，MCP！"}
        )
        print(f"调用 echo 结果：{resp.json()['result']}")

if __name__ == "__main__":
    asyncio.run(main())