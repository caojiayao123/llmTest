"""
这个案例实现了一个求解 24 点游戏的程序，借助 OpenAI 的语言模型生成可能的算式组合，并对这些组合进行评估和筛选，以找出能得到 24 的算式。

"""

# 从 game24 模块中导入 propose_prompt 和 value_prompt，这两个变量可能是用于向 OpenAI 模型提问的提示模板
from game24 import propose_prompt, value_prompt
# 导入 OpenAI 库，用于与 OpenAI 的 API 进行交互
from openai import OpenAI
# 导入 dotenv 库，用于加载环境变量，通常用于存储 API 密钥
from dotenv import load_dotenv
# 加载环境变量
load_dotenv()
# 初始化 OpenAI 客户端
client = OpenAI()

# 定义一个函数，用于向 OpenAI 模型发送请求并获取回复
def chatgpt(prompt, model="qwen2.5-coder-3b-instruct", n=1) -> list:
    # 构建消息列表，包含用户的提示内容
    messages = [{"role": "user", "content": prompt}]
    # 用于存储模型的回复
    outputs = []
    # 循环请求，每次最多请求 20 个回复
    while n > 0:
        cnt = min(n, 20)
        n -= cnt
        # 调用 OpenAI API 发送请求
        res = client.chat.completions.create(model=model, messages=messages, n=cnt)
        print('res:', res)
        # 将模型的回复添加到 outputs 列表中
        outputs.extend([choice.message.content for choice in res.choices])
        print('outputs:', outputs)
    return outputs

# 第一轮思考函数，根据输入生成可能的算式组合
def first_think(input):
    # 调用 chatgpt 函数，根据 propose_prompt 模板生成可能的算式
    proposals = chatgpt(propose_prompt.format(input=input))[0].split('\n')
    # 每个元素后加上换行符，方便后续拼接
    proposals = [_ + '\n' for _ in proposals]
    print('proposals:', proposals)
    # 创建对应的索引列表
    ids = list(range(len(proposals)))
    print('ids:', ids)
    return (ids, proposals)

# 第一轮评估函数，对生成的算式组合进行评估
def first_evaluate(proposals):
    # 用于存储每个算式组合的得分
    values = []
    for proposal in proposals:
        # 从算式组合中提取当前剩余的数字
        current_numbers = proposal.strip().split('\n')[-1].split('left: ')[-1].split(')')[0]
        print('current_numbers:', current_numbers)
        # 如果当前数字已经评估过，直接得分为 0
        if current_numbers in value_cache:
            values.append(0)
            continue
        # 调用 chatgpt 函数，根据 value_prompt 模板评估当前数字的得分
        value_outputs = chatgpt(value_prompt.format(input=current_numbers), n=3)
        print(value_outputs, 'value_outputs')
        print('1111111：', current_numbers)
        # 将当前数字添加到已评估列表中
        value_cache.append(current_numbers)
        value = 0
        try:
            # 计算得分，将三次评估的结果相加
            value = sum([float(_.split('\n')[-1].split('left: ')[-1]) for _ in value_outputs])
        except:
            pass
        values.append(value)
        # 打印日志，显示算式组合和得分
        temp = proposal.replace("\n", "\\n")
        print(f"[{temp}] 得分: {value}")
    return values

# 第一轮筛选函数，根据得分筛选出前 5 个最有可能得到 24 的算式组合
def first_screen(ids, values):
    # 按照得分从高到低排序，选择前 5 个索引
    select_ids = sorted(ids, key=lambda i: values[i], reverse=True)[:5]
    # 根据索引选择对应的算式组合
    select_proposals = [proposals[select_id] for select_id in select_ids]
    return select_proposals

# 第二轮思考函数，根据第一轮筛选出的算式组合生成新的算式组合
def second_think(select_proposals):
    # 用于存储新的算式组合
    proposals = []
    for proposal in select_proposals:
        # 从第一轮候选结果中提取当前剩余的数字
        current_numbers = proposal.strip().split('\n')[-1].split('left: ')[-1].split(')')[0]
        # 调用 chatgpt 函数，根据 propose_prompt 模板生成新的算式
        p = chatgpt(propose_prompt.format(input=current_numbers))[0].split('\n')
        # 将第一轮的结果和本次生成的结果拼接
        for item in p:
            proposals.append(proposal + item + '\n')
    # 创建对应的索引列表
    ids = list(range(len(proposals)))
    return (ids, proposals)

# 第二轮评估函数，对第二轮生成的算式组合进行评估
def second_evaluate(proposals):
    # 用于存储每个算式组合的得分
    values = []
    for proposal in proposals:
        # 从算式组合中提取当前剩余的数字
        current_numbers = proposal.strip().split('\n')[-1].split('left: ')[-1].split(')')[0]
        # 如果当前数字已经评估过，直接得分为 0
        if current_numbers in value_cache:
            values.append(0)
            continue
        # 调用 chatgpt 函数，根据 value_prompt 模板评估当前数字的得分
        value_outputs = chatgpt(value_prompt.format(input=current_numbers), n=3)
        print(value_outputs, 'value_outputs')
        # 将当前数字添加到已评估列表中
        value_cache.append(current_numbers)
        value = 0
        try:
            # 计算得分，将三次评估的结果相加
            value = sum([float(_.split('\n')[-1].split('left: ')[-1]) for _ in value_outputs])
        except:
            pass
        values.append(value)
        # 打印日志，显示算式组合和得分
        temp = proposal.replace("\n", "\\n")
        print(f"[{temp}] 得分: {value}")
    return values

# 第二轮筛选函数，根据得分筛选出前 5 个最有可能得到 24 的算式组合
def second_screen(values):
    # 这里的 ids 和 proposals 是全局变量，在代码中没有正确传递，会导致错误
    select_ids = sorted(ids, key=lambda i: values[i], reverse=True)[:5]
    select_proposals = [proposals[select_id] for select_id in select_ids]
    return select_proposals

# 第三轮思考函数，根据第二轮筛选出的算式组合生成新的算式组合
def third_think(select_proposals):
    # 用于存储新的算式组合
    proposals = []
    for proposal in select_proposals:
        # 从第二轮候选结果中提取当前剩余的数字
        current_numbers = proposal.strip().split('\n')[-1].split('left: ')[-1].split(')')[0]
        # 调用 chatgpt 函数，根据 propose_prompt 模板生成新的算式
        p = chatgpt(propose_prompt.format(input=current_numbers))[0].split('\n')
        # 将第二轮的结果和本次生成的结果拼接
        for item in p:
            proposals.append(proposal + item + '\n')
    return proposals

# 第三轮评估函数，找出能得到 24 的算式组合
def third_evaluate(proposals):
    # 用于存储能得到 24 的算式组合
    result = []
    for proposal in proposals:
        # 从算式组合中提取当前剩余的数字
        current_numbers = proposal.strip().split('\n')[-1].split('left: ')[-1].split(')')[0]
        # 如果当前数字为 24，将该算式组合添加到结果列表中
        if current_numbers == '24':
            result.append(proposal)
    return result

# 结果输出函数，打印最终结果
def GetResult(result):
    print(f"输入的数字为：{input}。")
    if len(result) == 0:
        print("无法获得 24")
    else:
        print("获得 24 的算式有:")
        for r in result:
            print("=================")
            print(r)

# 程序主入口
if __name__ == '__main__':
    # 用于存储已经评估过的数字
    value_cache = []
    # 输入的数字
    input = "5 8 11 13"
    print("第一轮：思考生成中......")
    # 第一轮思考，生成可能的算式组合
    ids, proposals = first_think(input)
    print("第一轮思考完毕，结果：", ids, proposals)

    print("第一轮：评估结果中......")
    # 第一轮评估，对生成的算式组合进行评估
    values = first_evaluate(proposals)
    print("第一轮评估完毕，结果：", values)

    print("第一轮：筛选候选项......")
    # 第一轮筛选，根据得分筛选出前 5 个算式组合
    select_proposals = first_screen(ids, values)
    print("第一轮候选项筛选完毕，结果：", select_proposals)

    print("第二轮：思考生成中......")
    # 第二轮思考，根据第一轮筛选结果生成新的算式组合
    ids, proposals = second_think(select_proposals)
    print('第二轮思考完毕，结果：', proposals)

    print("第二轮：评估结果中......")
    # 第二轮评估，对第二轮生成的算式组合进行评估
    values = second_evaluate(proposals)
    print("第二轮评估完毕，结果：", values)

    print("第二轮：筛选候选项中......")
    # 第二轮筛选，根据得分筛选出前 5 个算式组合
    select_proposals = second_screen(values)
    print("第二轮候选项筛选完毕，结果：", select_proposals)

    print("第三轮：思考生成中......")
    # 第三轮思考，根据第二轮筛选结果生成新的算式组合
    proposals = third_think(select_proposals)
    print("第三轮思考完毕，结果：", proposals)

    print("第三轮：评估结果中......")
    # 第三轮评估，找出能得到 24 的算式组合
    result = third_evaluate(proposals)
    print("第三轮评估完毕，结果：", result)

    print('获取最终结果结果......')
    # 输出最终结果
    GetResult(result)