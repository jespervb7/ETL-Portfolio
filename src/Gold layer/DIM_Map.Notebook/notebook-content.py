# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "a2c266c0-fd5d-425f-b295-659206dd3526",
# META       "default_lakehouse_name": "bronze_lakehouse",
# META       "default_lakehouse_workspace_id": "15e16e7e-2eb9-497f-af64-559ca7ee3b52",
# META       "known_lakehouses": [
# META         {
# META           "id": "a2c266c0-fd5d-425f-b295-659206dd3526"
# META         }
# META       ]
# META     },
# META     "warehouse": {
# META       "default_warehouse": "f7886d0a-5a53-87a2-4caa-5e6b9742fa2a",
# META       "known_warehouses": [
# META         {
# META           "id": "f7886d0a-5a53-87a2-4caa-5e6b9742fa2a",
# META           "type": "Datawarehouse"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

import com.microsoft.spark.fabric

df = spark.sql("""
    SELECT
            row_number() OVER (ORDER BY map_id) AS map_key
        ,   map_id
        ,   map_ingame_name
        ,   map_realm
    FROM bronze_lakehouse.DeadByDaylight.maps
""")

df.write.mode("overwrite").synapsesql("jesper_gold_warehouse.deadbydaylight.dim_map")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
