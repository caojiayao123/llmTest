#思维树(Tree-of-thought, ToT)
"""
用比较通俗易懂的方式理解，ToT让 LLM：
- 问题分解：将复杂问题拆解为多个小问题，以便逐个解决，有大模型自己给出多条不同推理路径。
- 想法生成：在每个子问题上生成多种可能的解决方案。
- 状态评估：对生成的解决方案进行评估，筛选出最有潜力的选项，决定下一步行动方案。
- 搜索算法选择：结合广度优先搜索（BFS）或深度优先搜索（DFS）等算法，系统性地探索思维树，优化决策过程，必要时向前或向后追溯，以便实现进行全局决策。

现在大模型能力相比2023年论文提出时，已经有了很大的提示，特别是很多大模型具有深度思考的能力，这个时候无需思维树也能获得不错的结果

"""
#提示词在大模型应用中直接使用，也可以看到效果
from openai import OpenAI

from dotenv import load_dotenv  # pip install python-dotenv -i https://pypi.tuna.tsinghua.edu.cn/simple
load_dotenv()
client = OpenAI()
prompt = """
小明100米跑成绩：10.5秒，1500米跑成绩：3分20秒，铅球成绩：12米。他适合参加哪些搏击运动训练?

请根据以上成绩，分析候选人在速度、耐力、力量三方面素质的分档。分档包括：强（3），中（2），弱（1）三档

需要速度强的运动有哪些。给出10个例子,需要耐力强的运动有哪些。给出10个例子,需要力量强的运动有哪些。给出10个例子

分别分析上面给的10个运动对速度、耐力、力量方面素质的要求: 强（3），中（2），弱（1）

根据上面的分析：生成一篇小明适合那种运动训练的分析报告
"""

def get_completion(prompt, model="qwen-max-2025-01-25"):
    messages = [
        {"role": "user", "content": prompt}
    ]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0,  # 模型输出的随机性，0 表示随机性最小
    )
    return response.choices[0].message.content
print(get_completion(prompt))