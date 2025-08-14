from lib.ConfigReader import get_app_config
def order_schema():
    return '''order_id int,customer_id int,order_date Date,order_amount double,order_status string
'''
def get_order_df(spark,env):
    conf=get_app_config(env)
    file_path=conf['order.file.path']
    return spark.read \
       .format('csv') \
       .schema(order_schema()) \
       .load(file_path)

def customer_schema():
    return '''customer_id int,customer_name string,age int,city string,join_date date
'''
def get_customer_df(spark,env):
    conf=get_app_config(env)
    file_path=conf['customer.file.path']
    return spark.read \
       .format('csv') \
       .schema(customer_schema()) \
       .load(file_path)

def product_schema():
    return '''product_id int,product_name string,category string,price double
'''
def get_product_df(spark,env):
    conf=get_app_config(env)
    file_path=conf['product.file.path']
    return spark.read \
       .format('csv') \
       .schema(product_schema()) \
       .load(file_path)
