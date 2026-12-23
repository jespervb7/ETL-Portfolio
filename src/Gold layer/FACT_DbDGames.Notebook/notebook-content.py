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

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC SELECT
# MAGIC         survivor_id
# MAGIC     ,   map_id
# MAGIC     ,   killer_id
# MAGIC     ,   item_id
# MAGIC     ,   addon_id
# MAGIC     ,   date_game_played
# MAGIC     ,   personal_hook_stages
# MAGIC     ,   team_hook_stages
# MAGIC     ,   fresh_hooks
# MAGIC     ,   amount_of_survivors_escaped
# MAGIC     ,   generators_completed
# MAGIC     ,   blood_points
# MAGIC     ,   escaped_through_hatch
# MAGIC     ,   did_killer_quit
# MAGIC     ,   was_killer_farming
# MAGIC     ,   did_game_have_cheater
# MAGIC     ,   game_mode
# MAGIC     ,   game_type
# MAGIC FROM bronze_lakehouse.DeadByDaylight.games

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Write to the warehouse (database.schema.table)
df.write.mode("overwrite").synapsesql("jesper_gold_warehouse.dbo.FACT_DbDGames")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
