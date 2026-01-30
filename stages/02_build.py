import pandas as pd
import glob
import os
import sys

def build_brick():
    input_dir = 'download'
    output_path = 'brick/data.parquet'
    
    # Find CSV files
    csv_files = glob.glob(os.path.join(input_dir, '*.csv'))
    if not csv_files:
        print("No CSV files found in download directory.")
        sys.exit(1)
        
    print(f"Found files: {csv_files}")
    
    dfs = []
    for f in csv_files:
        df = pd.read_csv(f)
        # Check if this looks like the main dataset (has smiles)
        if 'smiles' in df.columns or 'SMILES' in df.columns:
            # Add source filename to track origin if we merge multiple
            df['source_file'] = os.path.basename(f)
            dfs.append(df)
            
    if not dfs:
        print("No suitable CSV files with SMILES found.")
        # Fallback: try loading without SMILES check just in case naming is different
        for f in csv_files:
             dfs.append(pd.read_csv(f).assign(source_file=os.path.basename(f)))
    
    if not dfs:
        sys.exit("Failed to load any data.")

    # Concatenate all frames
    final_df = pd.concat(dfs, ignore_index=True)
    
    # Standardize columns
    final_df.columns = [c.lower().strip().replace('-', '_').replace(' ', '_') for c in final_df.columns]
    
    # Ensure smiles column exists and is named 'smiles'
    if 'smiles' not in final_df.columns:
        print("Warning: 'smiles' column not found in standardized columns.")
        # Check for similar names
        possible_smiles = [c for c in final_df.columns if 'smiles' in c or 'mol' in c]
        if possible_smiles:
            print(f"Renaming {possible_smiles[0]} to smiles")
            final_df.rename(columns={possible_smiles[0]: 'smiles'}, inplace=True)
    
    # Save to parquet
    print(f"Saving {len(final_df)} records to {output_path}")
    final_df.to_parquet(output_path, index=False)

if __name__ == "__main__":
    build_brick()
