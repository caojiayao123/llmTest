

"""
此案例运用 Streamlit 构建了一个 Web 应用程序，功能是让用户输入表结构与 SQL 需求，接着借助 OpenAI 的 API 生成相应的 SQL 语句。
具体流程如下：
导入必要的库，像 OpenAI、Streamlit 以及 dotenv。
加载环境变量并初始化 OpenAI 客户端。
定义 get_completion 函数，该函数用于生成提示信息并调用 OpenAI API 来获取 SQL 语句。
运用 Streamlit 搭建用户界面，包含输入表结构数量、表结构内容、SQL 需求以及提交按钮。
当用户点击提交按钮时，检查输入是否完整，若完整则调用 get_completion 函数获取 SQL 语句并显示结果；若不完整则给出警告。

Streamlit 是一个用于构建数据科学应用程序的开源 Python 库。它可以帮助开发者快速创建具有交互式元素的 Web 应用程序，特别是那些涉及数据可视化、仪表板和数据分析的应用。


"""
from openai import OpenAI
import streamlit as st  #  pip install streamlit  -i https://pypi.tuna.tsinghua.edu.cn/simple

"""
Streamlit 是一个用于构建数据科学应用程序的开源 Python 库。它可以帮助开发者快速创建具有交互式元素的 Web 应用程序，特别是那些涉及数据可视化、仪表板和数据分析的应用。
"""
from dotenv import load_dotenv
load_dotenv()  # 加载环境变量，通常用于读取 OpenAI API 密钥
client = OpenAI()  # 初始化 OpenAI 客户端

def get_completion(table_structures, sql_requirements, model="qwen-coder-plus-latest"):
    # 定义指令，告知模型要扮演专业的 SQL 编写工程师
    instruction = """
    你是一位专业的 SQL 编写工程师，可以根据表结构和用户输入，生成 SQL 语句。
    """
    # 提供一个示例，展示表结构、用户需求以及对应的 SQL 语句
    examples = """
        表结构如下：
        orders (
            id INT PRIMARY KEY NOT NULL, 
            customer_id INT NOT NULL,
            product_id INT NOT NULL, 
            price DECIMAL(10, 2) NOT NULL,
            STATUS INT NOT NULL CHECK (STATUS IN (0, 1, 2)), -- 确保订单状态在 0, 1, 2 之间
            create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            pay_time TIMESTAMP NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        );
        customers (
            id INT PRIMARY KEY NOT NULL, -- 主键，不允许为空
            customer_name VARCHAR(255) NOT NULL, -- 客户名，不允许为空
            email VARCHAR(255) UNIQUE, -- 邮箱，唯一
            register_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP -- 注册时间，默认为当前时间
        );

        products (
            id INT PRIMARY KEY NOT NULL, -- 主键，不允许为空
            product_name VARCHAR(255) NOT NULL, -- 产品名称，不允许为空
            price DECIMAL(10,2) NOT NULL -- 价格，不允许为空
        );
        用户需求：
        哪个用户消费最高？消费多少？
        生成的 SQL：
        SELECT customer_id, SUM(price) AS total_spent FROM orders GROUP BY customer_id ORDER BY total_spent DESC LIMIT 1;
    """
    # 构建完整的提示信息，包含指令、示例、用户输入的表结构和 SQL 需求
    prompt = f"""
        {instruction}
        示例：
        {examples}
        表结构如下：
        {table_structures}
        用户输入：
        {sql_requirements}
    """
    print(prompt)  # 打印提示信息，方便调试
    # 定义消息列表，包含用户的提示信息
    messages = [{"role": "user", "content": prompt}]
    # 调用 OpenAI API 生成 SQL 语句
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0,  # 模型输出的随机性，0 表示随机性最小
        n=4  # 生成 4 个候选结果
    )
    # 返回第一个候选结果的内容
    return response.choices[0].message.content

# 设置 Streamlit 应用的标题
st.title("Text2SQL")

# 获取用户输入的表结构数量
num_tables = st.number_input('请输入你需要填写的表结构数量:', min_value=1, max_value=10, step=1)

# 创建用于填写表结构的输入框
table_structures = ""
for i in range(num_tables):
    # 为每个表结构创建一个文本输入框
    table_structure = st.text_area(f"请输入表结构 {i + 1}:")
    # 将用户输入的表结构添加到 table_structures 字符串中
    table_structures += table_structure + "\n"

# 新增 SQL 需求输入框
sql_requirements = st.text_area("请输入生成 SQL 的需求:")

# 当用户点击提交时，传递所有输入的数据到模型
if st.button("提交"):
    # 检查是否所有的表结构和 SQL 需求都已经填写
    if all(table_structures) and sql_requirements:
        # 打印用户输入的表结构和 SQL 需求，方便调试
        # print(table_structures, sql_requirements)
        # 调用 get_completion 函数生成 SQL 语句
        output = get_completion(table_structures, sql_requirements)
        # 在 Streamlit 应用中显示生成的 SQL 语句
        st.success(output)
    else:
        # 如果输入不完整，显示警告信息
        st.warning("请确保所有表结构和 SQL 需求已经填写")

# 这是一个示例 SQL 语句，可能是调试用的，暂时没有实际作用
# SELECT customer_id,  SUM(price) AS total_spent FROM orders CANTAG customers GROUP BY customer_id ORDER BY total_spent DESC LIMIT 1;















