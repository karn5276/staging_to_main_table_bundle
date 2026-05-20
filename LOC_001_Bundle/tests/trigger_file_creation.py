

dbutils.fs.ls("/Volumes/dev_catalog/dev_schema/trigger_vol/")
dbutils.fs.put("/Volumes/dev_catalog/dev_schema/trigger_vol/ok_to_load_staging_data.done", "", overwrite=True)
dbutils.fs.ls("/Volumes/dev_catalog/dev_schema/trigger_vol/")