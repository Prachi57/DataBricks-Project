
from pyspark.sql.functions import col, when

# Clean flights
silver_flights = flights.withColumn("distance", col("distance").cast("int")).withColumn("delay_minutes", col("delay_minutes").cast("int"))                         .filter(col("distance") > 0)

# Clean passengers
silver_passengers = passengers.withColumn("age", col("age").cast("int")).withColumn("gender", when(col("gender").isin("M", "Male"), "Male")
                                                    .when(col("gender").isin("F", "Female"), "Female")
                                                    .otherwise("Unknown")).filter(col("age") >= 0)

# Clean bookings
silver_bookings = bookings.withColumn("price", col("price").cast("double").withColumn("bags", col("bags").cast("int")).filter(col("price") >= 0)

# Enrich flights with carrier names
silver_flights = silver_flights.join(carriers, "carrier_id", "left")

# Register views
silver_flights.createOrReplaceTempView("silver_flights")
silver_passengers.createOrReplaceTempView("silver_passengers")
silver_bookings.createOrReplaceTempView("silver_bookings")
