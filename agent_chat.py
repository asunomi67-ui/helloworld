"""多轮对话：把历史消息一直留在 messages 列表里，模型就能"记住"上下文。

核心循环就三行：
    messages.append(用户的话)
    回复 = llm.invoke(messages)      # 每次都把完整历史发过去
    messages.append(回复)

key 从环境变量 OPENAI_API_KEY 读取（和 agent.py 一样，学校的 key）。
"""

from langchain_core.messages import AIMessage, HumanMessage
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="tju-llm",
    base_url="https://ai.tju.edu.cn/api/v3/",
    temperature=0,
)

messages = []   # 对话历史，全部存在这里

questions = [
    "你好，我叫小明，是计算机专业大三学生，最近在学习爬虫。",
    "给我推荐一个适合我的练手项目。",
    "你刚才推荐的项目，最难的部分是什么？",   # "刚才"、"你推荐的项目"都指代上一轮
]

for q in questions:
    messages.append(HumanMessage(content=q))
    resp = llm.invoke(messages)
    messages.append(AIMessage(content=resp.content))
    print(f"小明：{q}")
    print(f"AI：  {resp.content}")
    print()

print(f"对话历史现在共 {len(messages)} 条消息：")
for m in messages:
    print(f"  - {type(m).__name__:12} {m.content[:30]}...")
