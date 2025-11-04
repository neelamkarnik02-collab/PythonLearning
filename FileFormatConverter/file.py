import pandas as pd
import os
import json

def get_column_names(schemas, ds_name, sorting_key="column_position"):
    column_details = schemas[ds_name]
    columns_sorted = sorted(column_details, key=lambda col: col[sorting_key])
    return [col["column_name"] for col in columns_sorted]

def read_csv(fileName, schemas, ds_name):
    columns=get_column_names(schemas, ds_name)
    return pd.read_csv(fileName, names=columns)

def to_json(df, target_directory, ds_name, fileName):
    json_file_path = f"{target_directory}/{ds_name}/{fileName}"
    os.makedirs(f"{target_directory}/{ds_name}", exist_ok=True)
    df.to_json(json_file_path, orient="records", lines=True)


def file_converter(src_base_dir, tgt_dir, ds_name):
    schemas=json.load(open(f"{src_base_dir}/schemas.json"))

    df=read_csv(f"{src_base_dir}/{ds_name}.csv", schemas, ds_name)
    to_json(df, tgt_dir,ds_name, f"{ds_name}.json")


file_converter("data", "data/json", "departments")
