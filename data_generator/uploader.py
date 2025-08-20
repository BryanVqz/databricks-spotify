import boto3
import os
from datetime import datetime, timedelta

# --- CONFIGURE THESE ---
BUCKET_NAME = "krkn-spotify-data"

# Use yesterday's date folder (format YYYYMMDD)
yesterday = datetime.now() - timedelta(days=1)
date_folder = yesterday.strftime("%Y%m%d")
DATA_DIR = f"../daily_data/{date_folder}"

s3 = boto3.client('s3')

# If the folder doesn't exist, print a message and exit
if not os.path.exists(DATA_DIR):
    print(f"No data folder found for date {date_folder}")
    exit(1)

# Loop through files in the date folder
for filename in os.listdir(DATA_DIR):
    if filename.endswith('.json'):
        file_path = os.path.join(DATA_DIR, filename)
        s3_key = f"spotify_data/{date_folder}/{filename}"
        s3.upload_file(file_path, BUCKET_NAME, s3_key)
        print(f"Uploaded {filename} to S3 as {s3_key}")