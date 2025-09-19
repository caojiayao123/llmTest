"""
从JSON当中读取JSON
    1. import json => 借助JSON的工具包
        # 从文件当中读取JSON字符串并且转换成字典
    2. with open("data_json",'r',encoding='utf-8') as f:
        data_dict = json.load(f)
        print(data_dict)

总结:
    json.dumps和json.loads 主要用于内存当中的数据与JSON字符串之间的转换
    json.dump和json.load 则涉及到文件操作,用于将Python对象与文件的JSON数据之间的转换
"""
# 导入JSON工具包
import json
# 从文档读取JSON字符串并且转换成字典
with open("data.json","r",encoding='utf-8') as f:
    data_dict = json.load(f)
    print(data_dict)
    print(type(data_dict))