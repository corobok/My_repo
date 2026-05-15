import sys
from pyspark.sql import SparkSession 
from pprint import pprint
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType, FloatType

spark = SparkSession.builder.getOrCreate()

spark.sparkContext.setLogLevel("ERROR")
#Enforcing a schema
schema = StructType([StructField("publisher", StringType(), nullable = False),
                    StructField("title", StringType(), nullable = False),
                    StructField("snippet", StringType(), nullable = False),
                    StructField("newUrl", StringType(), nullable = False),
                    StructField("timestamp", StringType(), nullable = False)])



data = spark.read.options(header=True).schema(schema).csv("./data/news_data.csv")

sys.stdout.flush() 

print("\n=== ВЫВОД ДАННЫХ В ТЕРМИНАЛ ===")
data.show(10, truncate = True)

print("=== СХЕМА ДАННЫХ ===")
data.printSchema()

pprint(data.dtypes)