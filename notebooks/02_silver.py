# ============================================================
# 02_silver.py  -  Microsoft Fabric notebook (Silver layer)
# ============================================================
# HOW TO RUN IN FABRIC
#   1. Workspace ws-marketing -> New item -> Notebook
#      Name it 02_silver (workspace listing may show nb_02_silver).
#   2. Add data -> Type = Lakehouse -> lh_marketing, make default.
#      Do NOT choose the SQL analytics endpoint (read-only).
#   3. Paste this code into one cell and run it.
#      Bronze must already exist: table bronze_bank.
#
# EXPECTED OUTPUT
#   accepted 41188
#   rejected 0
#
# SILVER RULE
#   Silver = cleaned, typed, validated data.
#   Bad rows are never silently dropped: they go to
#   quarantine_bank so data quality is visible and auditable.
# ============================================================

from pyspark.sql import functions as F

# Read Bronze Delta table from the default lakehouse.
bronze = spark.table("bronze_bank")

# Cast whole-number columns to int, one column per line.
bronze = bronze.withColumn("age", F.col("age").cast("int"))
bronze = bronze.withColumn("duration", F.col("duration").cast("int"))
bronze = bronze.withColumn("campaign", F.col("campaign").cast("int"))
bronze = bronze.withColumn("pdays", F.col("pdays").cast("int"))
bronze = bronze.withColumn("previous", F.col("previous").cast("int"))

# Cast decimal columns to double, one column per line.
bronze = bronze.withColumn("emp_var_rate", F.col("emp_var_rate").cast("double"))
bronze = bronze.withColumn("cons_price_idx", F.col("cons_price_idx").cast("double"))
bronze = bronze.withColumn("cons_conf_idx", F.col("cons_conf_idx").cast("double"))
bronze = bronze.withColumn("euribor3m", F.col("euribor3m").cast("double"))
bronze = bronze.withColumn("nr_employed", F.col("nr_employed").cast("double"))

# Validation rules, one rule per line so each is easy to explain.
# Rule 1: age must be a plausible adult age.
age_valid = F.col("age").between(17, 100)

# Rule 2: target y must be exactly yes or no.
target_valid = F.col("y").isin("yes", "no")

# Rule 3: campaign = calls in this campaign, must be at least 1.
campaign_valid = F.col("campaign") >= 1

# A row is valid only if every rule passes.
valid = age_valid & target_valid & campaign_valid

# If a cast failed, the value is null and the rule result is null.
# coalesce turns null into False, so bad rows go to quarantine
# instead of disappearing from both outputs.
valid = F.coalesce(valid, F.lit(False))

# Split into quarantine (bad) and silver (good).
quarantine = bronze.filter(~valid)
silver = bronze.filter(valid)

# subscribed: 1 if the client subscribed to a term deposit, else 0.
# A 0/1 flag makes DAX simple: SUM(subscribed) = subscriptions.
silver = silver.withColumn("subscribed", (F.col("y") == "yes").cast("int"))

# previously_contacted: pdays = 999 means "not contacted in a
# previous campaign" in this dataset. Any other value means yes.
silver = silver.withColumn(
    "previously_contacted", (F.col("pdays") != 999).cast("int")
)

# NOTE on duration: it is cast and kept for descriptive analysis
# only. Never use duration to decide whom to call next, because
# call duration is known only AFTER the call. Using it for
# targeting leaks the answer.

# Write both Delta tables. Overwrite keeps reruns idempotent.
quarantine.write.format("delta").mode("overwrite").option(
    "overwriteSchema", True
).saveAsTable("quarantine_bank")

silver.write.format("delta").mode("overwrite").option(
    "overwriteSchema", True
).saveAsTable("silver_bank")

# Verification prints. Accepted + rejected must equal Bronze rows.
print("accepted", silver.count())
print("rejected", quarantine.count())
