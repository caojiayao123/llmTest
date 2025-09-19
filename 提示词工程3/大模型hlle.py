import os
from openai import OpenAI
from dotenv import load_dotenv  # pip install python-dotenv -i https://pypi.tuna.tsinghua.edu.cn/simple
load_dotenv()  # 从我们的env文件中加载出对应的环境变
client = OpenAI()  #  创建大模型对象
completion = client.chat.completions.create(
    model="qwen-plus",  # 此处以qwen-plus为例，可按需更换模型名称。模型列表：https://help.aliyun.com/zh/model-studio/getting-started/models
    messages=[
        {'role': 'system', 'content': 'You are a helpful assistant.'},
        {'role': 'user', 'content': '你是谁？'}],
)
# model_dump_json() 把模型返回的内容转换为json格式
print(completion.model_dump_json())


