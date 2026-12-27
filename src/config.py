import pyspark
from delta import configure_spark_with_delta_pip

def get_spark_session(app_name: str = "DeltaLakehouse"):
    builder = (
        pyspark.sql.SparkSession.builder.appName(app_name)
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
        .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
        .config("spark.driver.memory", "3g")
        .config("spark.sql.shuffle.partitions", "4")
        .config("spark.driver.host", "127.0.0.1")
        .config("spark.master", "local[2]")
    )
    return configure_spark_with_delta_pip(builder).getOrCreate()