import pandas as pd
import json

def verify():
    print("Verifying parquet...")
    df = pd.read_parquet('brick/data.parquet')
    print(f"Rows: {len(df)}")
    print(f"Columns: {df.columns.tolist()}")
    
    if 'smiles' not in df.columns:
        raise Exception("Missing SMILES column")
    
    print("Verifying metadata...")
    with open('.bb/brick.jsonld') as f:
        json.load(f)
    with open('.bb/provenance.jsonld') as f:
        json.load(f)
    with open('.bb/datapackage.json') as f:
        json.load(f)
        
    print("Verification passed.")

if __name__ == "__main__":
    verify()
