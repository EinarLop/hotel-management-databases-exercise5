import json
import math
import os
from datetime import datetime
from collections import defaultdict

def split_json():
    with open("Reservations.json", 'r') as f:
        data = json.load(f)

    chunk_size = math.ceil(len(data) / 10)

    for i in range(10):
        chunk = data[i * chunk_size: (i + 1) * chunk_size]
        with open(f"split_{i}.json", 'w') as f:
            json.dump(chunk, f, indent=4)
    return [f"split_{i}.json" for i in range(10)]

def calculate_days(checkin, checkout):
    date_format = "%Y-%m-%d"
    start = datetime.strptime(checkin, date_format)
    end = datetime.strptime(checkout, date_format)
    return (end - start).days

# Mapper
def mapper(file_path):
    intermediate_results = []
    with open(file_path, 'r') as f:
        data = json.load(f)
        for record in data:
            room = record['Room']
            days = calculate_days(record['Checkin'], record['Checkout'])
            intermediate_results.append((room, days))
    return intermediate_results

# Reducer
def reducer(all_mapped_data):
    occupancy_totals = defaultdict(int)
    for room, days in all_mapped_data:
        occupancy_totals[room] += days
    return dict(occupancy_totals)

def map_reduce():
    print("Map Reduce: Started")

    # Split JSON
    split_files = split_json()

    # Map
    all_intermediate_data = []
    for file in split_files:
        all_intermediate_data.extend(mapper(file))

    # Reduce
    final_results = reducer(all_intermediate_data)

    output_filename = 'room_occupancy_results.json'
    with open(output_filename, 'w') as f:
        json.dump(final_results, f, indent=4)

    # Clean files
    for file in split_files:
        os.remove(file)

    print("Map Reduce: Done")

if __name__ == "__main__":
    map_reduce()