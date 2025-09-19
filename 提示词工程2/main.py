# 导入 gradio 库，用于创建交互式界面
import gradio as gr
# 导入 OpenAI 库，用于与 OpenAI 的 API 进行交互
from openai import OpenAI
# 导入 dotenv 库中的 load_dotenv 函数，用于加载环境变量
from dotenv import load_dotenv

# 加载 .env 文件中的环境变量，通常包含 API 密钥等敏感信息
load_dotenv()
# 创建 OpenAI 客户端实例，使用加载的环境变量中的 API 密钥进行身份验证
client = OpenAI()
# 导入 asyncio 库，用于支持异步编程
import asyncio


# 定义一个名为 CostAnalysisPipeline 的类，用于封装企业业绩分析的一系列操作
class CostAnalysisPipeline:
    # 定义一个方法 LLM_QA，用于向大语言模型（LLM）发送问题并获取答案
    def LLM_QA(self, llm_q):
        # 构造一个向 LLM 提问的模板，将用户输入的问题嵌入其中
        qa_template = f"""你是一个企业业绩分析专家，请回答以下问题：
        {llm_q}
        请给出详细和精确的分析。"""
        try:
            # 调用 OpenAI 的聊天完成 API，向指定模型发送消息
            response = client.chat.completions.create(
                # 这里的 "qwen-turbo" 可能有误，推测应替换为 OpenAI 支持的模型，如 "gpt-3.5-turbo"
                model="qwen-turbo",
                # 消息列表，包含用户角色和构造好的问题模板
                messages=[{"role": "user", "content": qa_template}],
                # 不使用流式响应
                stream=False
            )
            # 从响应中提取模型的回答，如果没有回答则返回默认提示
            answer = response.choices[0].message.content.strip() if response.choices else "无法提供答案"
            # 打印完整回答，方便调试查看
            print(f"完整回答: {answer}")
            # 返回模型的回答
            return answer
        except Exception as e:
            # 捕获 API 调用过程中可能出现的异常，并打印错误信息
            print(f"API调用失败: {e}")
            # 若出现异常，返回默认提示
            return "无法提供答案"

    # 定义一个方法 extract_financial_data，用于从财务报表文本中提取关键财务指标
    def extract_financial_data(self, report_text):
        # 构造提示信息，告知模型要从财务报表中提取的关键指标及相关要求
        prompt = (
            f"请从以下财务报表中提取关键指标：营业收入、净利润、每股收益、可以适当精简,但分析后需要保留发表日期时间信息"
            f"""总资产收益率、毛利率、净利率。\n\n,如果有多年数据，需要分析趋势
                输入数据：{report_text}"""
        )
        # 调用 LLM_QA 方法，将构造好的提示信息作为问题发送给模型，并返回结果
        return self.LLM_QA(prompt)

    # 定义一个方法 analyze_financial_indicators，用于根据财务数据计算同比增长率并进行年度对比分析
    def analyze_financial_indicators(self, report_text):
        # 构造提示信息，告知模型要根据财务数据进行的分析任务及相关要求
        prompt = (
            f"根据以下财务数据，计算营业收入同比增长率和净利润同比增长率，可以适当精简，但分析后需要保留发表日期时间信息"
            f"并生成年度对比分析。如果有多年数据，需要分析趋势\n\n输入数据：{report_text}"
        )
        # 调用 LLM_QA 方法，将构造好的提示信息作为问题发送给模型，并返回结果
        return self.LLM_QA(prompt)

    # 定义一个方法 predict_future_trends，用于根据当前财务数据预测未来三年的营业收入和净利润趋势
    def predict_future_trends(self, report_text):
        # 构造提示信息，告知模型要根据当前财务数据进行的预测任务及相关要求
        prompt = (
            f"根据以下当前财务数据，预测未来三年的营业收入和净利润趋势。但分析后需要保留发表日期时间信息\n\n"
            f"输入数据：{report_text}"
        )
        # 调用 LLM_QA 方法，将构造好的提示信息作为问题发送给模型，并返回结果
        return self.LLM_QA(prompt)

    # 定义一个方法 optimize_costs，用于根据业绩信息提出业绩优化建议
    def optimize_costs(self, report_text):
        # 构造提示信息，告知模型要根据业绩信息完成的优化建议任务及相关要求
        prompt = (
            f"根据以下业绩信息，提出业绩优化建议，可以适当精简,但分析后需要保留发表日期时间信息"
            f"如何提高企业的业绩效益。\n\n输入数据：{report_text}"
        )
        # 调用 LLM_QA 方法，将构造好的提示信息作为问题发送给模型，并返回结果
        return self.LLM_QA(prompt)

    # 定义一个方法 generate_final_report，用于根据提取的数据、分析结果、预测结果和优化建议生成最终的企业业绩分析报告
    def generate_final_report(self, extracted_data, analysis_result, prediction_result, optimization_result):
        # 构造提示信息，告知模型要根据给定的数据生成的报告内容及相关要求
        prompt = (
            f"根据以下数据，生成一份企业业绩分析报告，"
            f"报告包含财务分析、趋势预测和业绩优化建议。可以适当精简,但分析后需要保留发表日期时间信息\n\n"
            f"提取的财务数据：{extracted_data}\n\n"
            f"财务分析：{analysis_result}\n\n"
            f"趋势预测：{prediction_result}\n\n"
            f"业绩优化建议：{optimization_result}"
        )
        # 调用 LLM_QA 方法，将构造好的提示信息作为问题发送给模型，并返回结果
        return self.LLM_QA(prompt)

    # 定义一个方法 compare_reports，用于比较两份财务分析报告
    def compare_reports(self, report1, report2):
        # 构造提示信息，告知模型要对两份财务分析报告进行的比较任务及相关要求
        prompt = (
            f"以下是两家公司或者同一个公司不同时期财务分析报告，请先判断这是一个公司的不同时间报告还是不同公司的报告，然后对它们进行比较,需要关注财报的发表日期。可以适当精简\n\n"
            f"数据1的报告：{report1}\n\n"
            f"数据2的报告：{report2}"
        )
        # 调用 LLM_QA 方法，将构造好的提示信息作为问题发送给模型，并返回结果
        return self.LLM_QA(prompt)


# 定义一个异步函数 analyze_data，用于对单个财务报表文本进行全面分析
async def analyze_data(report_text):
    # 创建 CostAnalysisPipeline 类的实例
    pipeline = CostAnalysisPipeline()
    # 初始化一个空列表，用于存储分析过程中的各个结果
    results = []

    # 调用 pipeline 的 extract_financial_data 方法提取财务数据
    extracted_data = pipeline.extract_financial_data(report_text)
    # 将提取的财务数据添加到结果列表中，并添加相应的标题
    results.append(f"提取的财务数据:\n{extracted_data}\n")
    # 调用 pipeline 的 analyze_financial_indicators 方法分析财务指标
    analysis_result = pipeline.analyze_financial_indicators(report_text)
    # 将财务指标分析结果添加到结果列表中，并添加相应的标题
    results.append(f"财务指标分析:\n{analysis_result}\n")

    # 调用 pipeline 的 predict_future_trends 方法预测未来趋势
    prediction_result = pipeline.predict_future_trends(report_text)
    # 将未来趋势预测结果添加到结果列表中，并添加相应的标题
    results.append(f"未来趋势预测:\n{prediction_result}\n")

    # 调用 pipeline 的 optimize_costs 方法提出业绩优化建议
    optimization_result = pipeline.optimize_costs(report_text)
    # 将业绩优化建议添加到结果列表中，并添加相应的标题
    results.append(f"业绩优化建议:\n{optimization_result}\n")

    # 调用 pipeline 的 generate_final_report 方法生成最终报告
    final_report = pipeline.generate_final_report(
        extracted_data, analysis_result, prediction_result, optimization_result
    )
    # 将企业业绩分析报告添加到结果列表中，并添加相应的标题
    results.append(f"企业业绩分析报告:\n{final_report}\n")

    # 将结果列表中的所有元素用换行符连接成一个字符串，并返回该字符串和最终报告
    return "\n".join(results), final_report


# 定义一个异步函数 analyze_data_sequential，用于同时对两份财务报表文本进行分析
async def analyze_data_sequential(report_text1, report_text2):
    # 创建两个异步任务，分别对两份报告进行分析
    task1 = asyncio.create_task(analyze_data(report_text1))
    task2 = asyncio.create_task(analyze_data(report_text2))
    # 等待两个任务完成，并返回它们的结果
    return await asyncio.gather(task1, task2)

    # 以下代码为注释部分，可实现同样的功能，但使用了不同的方式
    # results = []
    # for future in asyncio.as_completed([task1, task2]):
    #     result = await future
    #     results.append(result)
    #
    # return results


# 定义一个异步函数 compare_reports，用于比较两份分析报告
async def compare_reports(report1, report2):
    # 创建 CostAnalysisPipeline 类的实例
    pipeline = CostAnalysisPipeline()
    # 调用 pipeline 的 compare_reports 方法比较两份报告，并返回结果
    return pipeline.compare_reports(report1, report2)


# 创建一个 Gradio 块式界面
with gr.Blocks() as demo:
    # 在界面上添加一个 Markdown 文本，作为界面的标题
    gr.Markdown("## 企业业绩分析")
    # 创建一个行布局，将界面分为两列
    with gr.Row():
        # 创建第一列布局
        with gr.Column():
            # 创建一个文本框，用于用户输入第一个财务报表文本数据
            input1 = gr.Textbox(label="输入数据 1 (财务报表文本)", placeholder="请输入财务报表内容...")
            # 创建一个按钮，用于触发对第一个输入数据的分析操作
            analyze_button1 = gr.Button("分析 1")
            # 创建一个 Markdown 组件，用于显示第一个输入数据的分析结果
            output1 = gr.Markdown(label="分析结果 1")

        # 创建第二列布局
        with gr.Column():
            # 创建一个文本框，用于用户输入第二个财务报表文本数据
            input2 = gr.Textbox(label="输入数据 2 (财务报表文本)", placeholder="请输入财务报表内容...")
            # 创建一个按钮，用于触发对第二个输入数据的分析操作
            analyze_button2 = gr.Button("分析 2")
            # 创建一个 Markdown 组件，用于显示第二个输入数据的分析结果
            output2 = gr.Markdown(label="分析结果 2")

    # 为第一个分析按钮添加点击事件处理函数，点击时调用 analyze_data 函数，将输入1作为输入，输出1作为输出
    analyze_button1.click(analyze_data, inputs=input1, outputs=[output1, output1])
    # 为第二个分析按钮添加点击事件处理函数，点击时调用 analyze_data 函数，将输入2作为输入，输出2作为输出
    analyze_button2.click(analyze_data, inputs=input2, outputs=[output2, output2])

    # 创建一个按钮，用于触发对两份分析报告的比较操作
    compare_button = gr.Button("比较报告")
    # 创建一个 Markdown 组件，用于显示两份分析报告的比较结果
    compare_output = gr.Markdown(label="比较结果")

    # 为比较按钮添加点击事件处理函数，点击时调用 compare_reports 函数，将输出1和输出2作为输入，比较输出作为输出
    compare_button.click(compare_reports, inputs=[output1, output2], outputs=compare_output)

# 如果当前脚本作为主程序运行
if __name__ == "__main__":
    # 启动 Gradio 界面，使其可以在浏览器中访问
    demo.launch()
