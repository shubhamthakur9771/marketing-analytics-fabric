# ============================================================
# 01_bronze.py  -  Microsoft Fabric notebook (Bronze layer)
# ============================================================
# HOW TO RUN IN FABRIC
#   1. Workspace ws-marketing -> New item -> Notebook
#      Name it 01_bronze (workspace listing may show nb_01_bronze).
#   2. Add data -> choose Type = Lakehouse -> lh_marketing.
#      IMPORTANT: two items can show with similar names.
#      Choose the Lakehouse, NOT the SQL analytics endpoint.
#      The endpoint is read-only SQL; the notebook needs Files
#      plus writable Delta Tables.
#   3. Make lh_marketing the default lakehouse for this notebook.
#      That is why the relative path "Files/landing/..." works:
#      Fabric resolves it against the attached default lakehouse,
#      like a Databricks notebook using its default catalog/schema.
#   4. Paste this code into one cell and run it.
#
# EXPECTED OUTPUT
#   rows 41188
#   columns 21
#
# BRONZE RULE
#   Bronze = raw data, landed faithfully. No business logic,
#   no filtering, no type fixing here. Only two safe changes:
#   dotted column names -> underscores, and a tracing id.
# ============================================================

from pyspark.sql import functions as F

# In Fabric, "spark" is already created for you, same as Databricks.
# Do not create a SparkSession yourself.

# Read the raw CSV from Lakehouse Files.
# The UCI file is semicolon-separated, so sep must be ";".
# If sep is wrong, you get one giant column instead of 21.
raw = spark.read.option("header", True).option("sep", ";").option("quote", '"').csv(
    "Files/landing/bank-additional-full.csv"
)

# Rename dotted columns so SQL/DAX tools handle them cleanly.
# Example: emp.var.rate -> emp_var_rate
for column_name in raw.columns:
    if "." in column_name:
        new_name = column_name.replace(".", "_")
        raw = raw.withColumnRenamed(column_name, new_name)

# Add a unique tracing id for every source row.
# monotonically_increasing_id is unique, but NOT 1, 2, 3 sequential.
# It is only for tracing a row back to Bronze, never for sorting.
bronze = raw.withColumn("source_row", F.monotonically_increasing_id())

# Write as a Delta table in the Lakehouse Tables area.
# overwrite + overwriteSchema makes the notebook safely re-runnable.
bronze.write.format("delta").mode("overwrite").option(
    "overwriteSchema", True
).saveAsTable("bronze_bank")

# Verification prints. Compare with the expected output above.
print("rows", bronze.count())
print("columns", len(bronze.columns))
