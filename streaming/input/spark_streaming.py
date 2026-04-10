from pyspark.sql import SparkSession
from pyspark.sql.functions import hour

spark = SparkSession.builder.appName("Fraud").getOrCreate()

df = spark.readStream.schema("transaction_id INT, amount DOUBLE, timestamp TIMESTAMP")\
    .csv("streaming/input")

df = df.withColumn("hour", hour("timestamp"))

query = df.writeStream.format("console").start()
query.awaitTermination()