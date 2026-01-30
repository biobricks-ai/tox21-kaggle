import os
import requests
import gzip
import shutil

def download_data():
    # Fallback to DeepChem mirror since Kaggle auth is missing in this env
    url = "https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/tox21.csv.gz"
    download_dir = 'download'
    os.makedirs(download_dir, exist_ok=True)
    
    gz_path = os.path.join(download_dir, "tox21.csv.gz")
    csv_path = os.path.join(download_dir, "tox21.csv")
    
    print(f"Downloading from {url}...")
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(gz_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=1024):
                f.write(chunk)
        print("Download complete. Unzipping...")
        
        with gzip.open(gz_path, 'rb') as f_in:
            with open(csv_path, 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)
        print(f"Extracted to {csv_path}")
        
        # Clean up gz
        os.remove(gz_path)
    else:
        raise Exception(f"Failed to download: {response.status_code}")

if __name__ == "__main__":
    download_data()
