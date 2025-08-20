import json
import random
import os
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()

def generate_record():
    yesterday = datetime.now() - timedelta(days=1)
    yesterday_start = datetime(yesterday.year, yesterday.month, yesterday.day, 0, 0, 0)
    yesterday_end = datetime(yesterday.year, yesterday.month, yesterday.day, 23, 59, 59)

    genres = [
        "Pop", "Rock", "Hip-Hop", "Jazz", "Electronic", "Reggaeton",
        "Classical", "Country", "R&B", "Folk", "Metal", "Indie"
    ]
    release_date = fake.date_between(start_date='-40y', end_date='today').strftime("%Y-%m-%d")
    duration_ms = random.randint(120000, 420000)

    return {
        "ts": fake.date_time_between(start_date=yesterday_start, end_date=yesterday_end).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "platform": random.choice(["ios", "android", "windows"]),
        "ms_played": random.randint(0, duration_ms),
        "conn_country": random.choice(["MX", "US", "CO"]),
        "ip_addr": fake.ipv4(),
        "track_name": fake.word().title() + " " + fake.word().title(),
        "artist_name": fake.name(),
        "album_name": fake.word().title() + " Album",
        "track_release_date": release_date,
        "genre": random.choice(genres),
        "duration_ms": duration_ms,
        "popularity": random.randint(0, 100),
        "explicit": random.choice([True, False]),
        "track_id": fake.uuid4(),
        "album_id": fake.uuid4(),
        "artist_id": fake.uuid4(),
        "reason_start": random.choice(["clickrow", "trackdone", "fwdbtn"]),
        "reason_end": random.choice(["trackdone", "endplay"]),
        "shuffle": random.choice([True, False]),
        "skipped": random.choice([True, False]),
        "offline": random.choice([True, False, None]),
        "offline_timestamp": None,
        "incognito_mode": random.choice([True, False]),
        "full_name": fake.name(),
        "email": fake.email()
    }

def main():
    yesterday = datetime.now() - timedelta(days=1)
    date_folder = yesterday.strftime("%Y%m%d")
    output_dir = f"../daily_data/{date_folder}"
    os.makedirs(output_dir, exist_ok=True)

    output_file = f'{output_dir}/spotify_data_{date_folder}_{datetime.now().strftime("%H%M%S")}.json'

    records = [generate_record() for _ in range(100)]
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    print(f"Generated {len(records)} records in {output_file}")

if __name__ == "__main__":
    main()