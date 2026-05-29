from dotenv import load_dotenv
load_dotenv()  # 加载 .env 文件中的 API Key

from my_agent.graph import build_agent

agent = build_agent()

# 测试数学题
result = agent.invoke({"messages": "What is 15 + 27?"})
print("Q: What is 15 + 27?")
print(f"A: {result['messages'][-1].content}")
print()

# 测试天气
result2 = agent.invoke({"messages": "What's the weather in Beijing?"})
print("Q: What's the weather in Beijing?")
print(f"A: {result2['messages'][-1].content}")
