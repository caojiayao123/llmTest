"""
这段代码的主要功能是使用pymysql库连接到 MySQL 数据库，并且在该数据库中创建三张表，分别为customers、products和orders。
"""

import pymysql  # 导入 pymysql 库，用于与 MySQL 数据库进行交互，可通过 'pip install pymysql  -i https://pypi.tuna.tsinghua.edu.cn/simple' 命令进行安装

# 数据库连接相关的配置信息
db_host = 'localhost'  # 数据库主机地址，这里表示本地主机
db_user = 'root'  # 数据库用户名
db_password = 'qwe123'  # 数据库密码
db_name = 'aimtest'  # 数据库名称

# 创建数据库连接
conn = pymysql.connect(
    host=db_host,
    user=db_user,
    password=db_password,
    database=db_name,
    charset='utf8mb4',  # 设置字符集为 utf8mb4，以支持更广泛的字符
    cursorclass=pymysql.cursors.DictCursor  # 使用字典形式返回查询结果
)

try:
    # 创建一个 Cursor 对象，用于执行 SQL 语句
    with conn.cursor() as cursor:
        # 定义创建表的 SQL 语句，包含创建 customers、products 和 orders 三张表的语句
        create_table_sql = '''
        CREATE TABLE  customers (
            id INT PRIMARY KEY NOT NULL, -- 主键，不允许为空
            customer_name VARCHAR(255) NOT NULL, -- 客户名，不允许为空
            email VARCHAR(255) UNIQUE, -- 邮箱，唯一
            register_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP -- 注册时间，默认为当前时间
        );
        CREATE TABLE  products (
            id INT PRIMARY KEY NOT NULL, 
            product_name VARCHAR(255) NOT NULL, 
            price DECIMAL(10,2) NOT NULL 
        );
        CREATE TABLE  orders (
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
        '''
        # 执行创建表的 SQL 语句
        cursor.execute(create_table_sql)

    # 提交事务，将创建表的操作持久化到数据库
    conn.commit()
except pymysql.MySQLError as e:
    # 若执行过程中出现 MySQL 相关错误，打印错误信息
    print(f"Error: {e}")
finally:
    # 无论是否出现异常，最后都关闭数据库连接
    conn.close()