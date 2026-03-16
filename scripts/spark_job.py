from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("BigDataPipeline") \
    .getOrCreate()

data = [("Alice", 30), ("Bob", 45), ("Charlie", 25)]
columns = ["Name", "Age"]

df = spark.createDataFrame(data, columns)
df.show()

spark.stop()