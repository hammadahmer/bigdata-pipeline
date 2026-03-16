from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("BigDataPipeline") \
    .getOrCreate()

data = [("Alice", 30), ("Bob", 45), ("Charlie", 25)]
columns = ["Name", "Age"]

df = spark.createDataFrame(data, columns)
# Filter users older than 30 (example transformation)
filtered_df = df.filter(df.Age > 30)

# Display filtered results
filtered_df.show()

spark.stop()