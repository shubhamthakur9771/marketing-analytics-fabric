# ============================================================
# 03_gold.py  -  Microsoft Fabric notebook (Gold layer)
# ============================================================
# HOW TO RUN IN FABRIC
#   1. Workspace ws-marketing -> New item -> Notebook
#      Name it 03_gold (workspace listing may show nb_03_gold).
#   2. Add data -> Type = Lakehouse -> lh_marketing, make default.
#      Do NOT choose the SQL analytics endpoint (read-only).
#   3. Before running, confirm Files/reference/assumptions.csv
#      exists in lh_marketing. In this build it was uploaded
#      manually first because the GitHub push was deferred;
#      later the pipeline Copy activity refreshes it from GitHub.
#   4. Paste this code into one cell and run it.
#      Silver must already exist: silver_bank + quarantine_bank.
#
# EXPECTED OUTPUT
#   dim_segment 926
#   dim_month 12
#   fact_contact 41188
#   dq_summary 2
#
# GOLD RULE
#   Gold = business-ready star schema for Power BI.
#   fact_contact  : one row per contact, with measures.
#   dim_segment   : who the contact group is.
#   dim_month     : month number/name for correct sorting.
#   dq_summary    : accepted/rejected counts for Data Quality.
# ============================================================

from pyspark.sql import functions as F

# Read cleaned Silver data.
silver = spark.table("silver_bank")

# Read illustrative cost/value assumptions.
# WARNING: these figures are MADE UP for portfolio modelling.
# cellular cost 4 per call, telephone cost 3 per call,
# value 120 per subscription. Label them illustrative everywhere.
assumptions = spark.read.option("header", True).csv(
    "Files/reference/assumptions.csv"
)
assumptions = assumptions.select(
    F.col("contact_type").alias("contact"),
    F.col("cost_per_call").cast("double").alias("cost_per_call"),
    F.col("value_per_subscription").cast("double").alias("value_per_subscription"),
)

# Month lookup: month abbreviation -> month number.
# Needed so Power BI sorts Mar, Apr, May... in calendar order,
# not alphabetical order. Note: source data has no Jan/Feb
# contacts, but dim_month still contains all 12 months.
month_rows = [
    ("jan", 1),
    ("feb", 2),
    ("mar", 3),
    ("apr", 4),
    ("may", 5),
    ("jun", 6),
    ("jul", 7),
    ("aug", 8),
    ("sep", 9),
    ("oct", 10),
    ("nov", 11),
    ("dec", 12),
]
months = spark.createDataFrame(month_rows, "month STRING, month_no INT")

# Age group: business-friendly bands instead of raw age.
age_group = F.when(F.col("age") < 30, "17-29")
age_group = age_group.when(F.col("age") < 40, "30-39")
age_group = age_group.when(F.col("age") < 50, "40-49")
age_group = age_group.when(F.col("age") < 60, "50-59")
age_group = age_group.otherwise("60+")
silver = silver.withColumn("age_group", age_group)

# Segment = age group + job + marital status + education.
# segment_key is a stable hash of the four segment columns,
# used as the dimension key in the star schema.
segment_columns = ["age_group", "job", "marital", "education"]
silver = silver.withColumn(
    "segment_key", F.sha2(F.concat_ws("|", *segment_columns), 256)
)


def save_table(dataframe, table_name):
    """Write one Gold Delta table and print its row count."""
    dataframe.write.format("delta").mode("overwrite").option(
        "overwriteSchema", True
    ).saveAsTable(table_name)
    print(table_name, dataframe.count())


# Dimension: one row per distinct segment. Expected 926.
dim_segment = silver.select("segment_key", *segment_columns).distinct()
save_table(dim_segment, "dim_segment")

# Dimension: month number + display name. Expected 12.
dim_month = months.withColumn("month_name", F.initcap("month"))
dim_month = dim_month.select("month_no", "month_name")
save_table(dim_month, "dim_month")

# Fact: join assumptions (by contact type) and month number.
# Left joins: a missing assumption must never drop a contact.
fact = silver.join(assumptions, "contact", "left")
fact = fact.join(months, "month", "left")

# Select business-friendly column names for Power BI.
fact = fact.select(
    F.col("source_row").alias("contact_id"),
    F.col("segment_key"),
    F.col("month_no"),
    F.col("day_of_week"),
    F.col("contact").alias("contact_type"),
    F.col("campaign").alias("calls_this_campaign"),
    F.col("previous").alias("previous_contacts"),
    F.col("poutcome").alias("previous_outcome"),
    F.col("previously_contacted"),
    F.col("duration").alias("duration_sec"),
    F.col("default").alias("credit_default"),
    F.col("housing").alias("housing_loan"),
    F.col("loan").alias("personal_loan"),
    F.col("emp_var_rate"),
    F.col("euribor3m"),
    F.col("subscribed"),
    (F.col("campaign") * F.col("cost_per_call")).alias("call_cost"),
    (F.col("subscribed") * F.col("value_per_subscription")).alias(
        "subscription_value"
    ),
)

# Safety assert: joins must not duplicate or drop contacts.
# If this fails, stop and fix the join keys. Do not publish.
assert fact.count() == silver.count(), "join changed the row count"

# Fact table. Expected 41188, same as Silver accepted.
save_table(fact, "fact_contact")

# Data-quality summary for the Power BI Data Quality page.
accepted_count = silver.count()
rejected_count = spark.table("quarantine_bank").count()
dq_rows = [("Accepted", accepted_count), ("Rejected", rejected_count)]
dq_summary = spark.createDataFrame(dq_rows, "status STRING, row_count BIGINT")
save_table(dq_summary, "dq_summary")
