from pyspark.sql import SparkSession

# Create Spark Session
spark = SparkSession.builder \
    .appName("MyFirstPySpark") \
    .master("local[*]") \
    .getOrCreate()

# Sample data
data = [
    (1, "Ravi", 25000),
    (2, "Kiran", 30000),
    (3, "Arun", 35000),
    (4, "Vijay", 40000)
]

# Define columns
columns = ["id", "name", "salary"]

# Create DataFrame
df = spark.createDataFrame(data, columns)

# Display Data
df.show()

# Display Schema
df.printSchema()

# Select columns
df.select("name", "salary").show()

# Filter records
df.filter(df.salary > 30000).show()

# Add new column
df.withColumn("bonus", df.salary * 0.10).show()

# Sort records
df.orderBy(df.salary.desc()).show()

# Stop Spark Session
spark.stop()