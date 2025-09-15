from pyspark.sql import SparkSession

# Create a Spark session
spark = SparkSession.builder \
    .appName("DataFrame Join Example") \
    .getOrCreate()

# Create DataFrames
data1 = [("Alice", 1), ("Bob", 2), ("Cathy", 3)]
data2 = [("Alice", "F"), ("Bob", "M"), ("Cathy", "F")]

df1 = spark.createDataFrame(data1, ["Name", "Id"])
df2 = spark.createDataFrame(data2, ["Name", "Gender"])

# Perform join
joined_df = df1.join(df2, on="Name", how="inner")

# Show the result0000
joined_df.show()