from awsglue.context import GlueContext
from pyspark.context import SparkContext
from pyspark.sql.functions import current_timestamp

RAW_BUCKET = "scn-notes-raw"
PROCESSED_BUCKET = "scn-notes-processed"

print("=== DEBUG START ===")
print("RAW_BUCKET =", RAW_BUCKET)
print("PROCESSED_BUCKET =", PROCESSED_BUCKET)
print("Raw path will be:", f"s3://{RAW_BUCKET}/*/*/*/*.json")
print("Processed path will be:", f"s3://{PROCESSED_BUCKET}/")
print("=== DEBUG END ===")

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

raw_path = f"s3://{RAW_BUCKET}/*/*/*/*.json"
df = spark.read.json(raw_path)

df = df.withColumn("processed_at", current_timestamp())
df = df.dropDuplicates(["title", "user_id"])

processed_path = f"s3://{PROCESSED_BUCKET}/"
df.write.mode("overwrite").parquet(processed_path)

print("ETL job completed successfully!")
