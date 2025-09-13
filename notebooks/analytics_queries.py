# Example Analytics Queries

# 1. Top 5 busiest airports
spark.sql('''
SELECT airport, COUNT(*) AS total_flights
FROM (
  SELECT origin AS airport FROM silver_flights
  UNION ALL
  SELECT destination AS airport FROM silver_flights
)
GROUP BY airport
ORDER BY total_flights DESC
LIMIT 5
''').show()

# 2. Average delay by carrier & month
spark.sql('''
SELECT carrier_name, month(flight_date) AS month, AVG(delay_minutes) AS avg_delay
FROM silver_flights
GROUP BY carrier_name, month
ORDER BY avg_delay DESC
''').show()
