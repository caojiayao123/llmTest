"""
将数据写入到JSON字符串
    1. import json => 借助JSON的工具包
    2. with open("JSON数据","操作文件模式",encoding="utf-8") as f:
        json.dump(字典,f,ensure_ascii=False)
        解释 =>
            with => 固定写法
            open => 打开JSON字符串
            操作文件模式 =>
                w => write => 写
                r => read => 读
                b => binary => 二进制
            encoding="utf-8" => 编码格式 => 我们一般广泛的认为 utf-8 为全球通用编码格式
            as f => as 取个小名,叫做f
            ensure_ascii=False => 将汉字不进行编码
"""
# 借助JSON的工具包
import json

# 定义一个字典
data_dict = {
    "name": "张三",
    "age": 30,
    "city": "长沙"
}

# 将字典转换成JSON数据,并且写入到文件当中
with open("data.json","w",encoding="utf-8") as f:
    json.dump(data_dict,f,ensure_ascii=False)

