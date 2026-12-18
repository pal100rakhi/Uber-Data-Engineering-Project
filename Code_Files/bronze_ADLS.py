# Databricks notebook source
import pandas as pd
files = [
{"file": "map_cities"},
{"file":"map_cancellation_reasons"},
{"file":"map_payment_methods"},
{"file":"map_ride_statuses"},
{"file":"map_vehicle_makes"},
{"file": "map_vehicle_types"},
{"file":"map_rides"}
]

for file in files:
    url=f"https://dluberprojectdev20.blob.core.windows.net/raw/ingestion/{file['file']}.json?sp=r&st=2026-12-14T18:38:14Z&se=2026-12-15T02:53:14Z&spr=https&sv=2026-02-06&sr=c&sig=arDdiiF0JeqW8AjoKy2OA3WOPcPu9FdvCBesZsPq7ho%3D"
    df = pd.read_json(url)
    df_spark = spark.createDataFrame(df)

    # Writing Data To the Bronze Layer
    df_spark.write.format("delta")\
            .mode("overwrite")\
            .option("overwriteSchema", "true")\
            .saveAsTable(f"uber.bronze.{file['file']}")

# COMMAND ----------

url = "https://dluberprojectdev20.blob.core.windows.net/raw/ingestion/map_rides.json?sp=r&st=2026-12-14T18:38:14Z&se=2026-12-15T02:53:14Z&spr=https&sv=2026-02-06&sr=c&sig=arDdiiF0JeqW8AjoKy2OA3WOPcPu9FdvCBesZsPq7ho%3D"

df = pd.read_json(url)
df_spark = spark.createDataFrame(df)
if not spark.catalog.tableExists("uber.bronze.bulk_rides"):
    df_spark.write.format("delta")\
            .mode("overwrite")\
            .saveAsTable(f"uber.bronze.bulk_rides")
    print("This will not run more than 1 time")


# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM uber.bronze.map_cities