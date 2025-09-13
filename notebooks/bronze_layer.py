from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TechFlight Bronze Layer").getOrCreate()

# Load CSVs
flights = spark.read.option("header", True).option("inferSchema", True).csv("/FileStore/techflight/flights.csv")
bookings = spark.read.option("header", True).option("inferSchema", True).csv("/FileStore/techflight/bookings.csv")
passengers = spark.read.option("header", True).option("inferSchema", True).csv("/FileStore/techflight/passengers.csv")
carriers = spark.read.option("header", True).option("inferSchema", True).csv("/FileStore/techflight/carriers.csv")
airports = spark.read.option("header", True).option("inferSchema", True).csv("/FileStore/techflight/airports.csv")

# Register as temporary views
flights.createOrReplaceTempView("bronze_flights")
bookings.createOrReplaceTempView("bronze_bookings")
passengers.createOrReplaceTempView("bronze_passengers")
carriers.createOrReplaceTempView("bronze_carriers")
airports.createOrReplaceTempView("bronze_airports")
