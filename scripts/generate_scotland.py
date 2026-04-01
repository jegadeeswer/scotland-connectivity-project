import pandas as pd
import numpy as np
import os

def generate_scottish_data(num_records=500):
    # 1. Define the path properly
    # This finds the directory where THIS script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Move up one level to the project root, then into the 'data' folder
    data_dir = os.path.join(script_dir, "..", "data")
    
    # 2. Create the folder if it's missing
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print(f"Created missing directory: {data_dir}")

    # --- Data Generation Logic ---
    prefixes = ['EH', 'G', 'AB', 'DD', 'FK', 'IV', 'KW', 'PA', 'PH']
    latitudes = np.random.uniform(54.8, 58.7, num_records)
    longitudes = np.random.uniform(-6.2, -2.0, num_records)
    
    postcodes = [f"{np.random.choice(prefixes)}{np.random.randint(1, 99)} {np.random.randint(1, 9)}{chr(np.random.randint(65, 90))}{chr(np.random.randint(65, 90))}" 
                 for _ in range(num_records)]

    df = pd.DataFrame({
        'postcode': postcodes,
        'latitude': latitudes,
        'longitude': longitudes,
        'current_signal_strength': np.random.uniform(0, 100, num_records)
    })
    
    # 3. Save using the absolute path
    file_path = os.path.join(data_dir, 'scottish_postcodes.csv')
    df.to_csv(file_path, index=False)
    
    print(f"Success! Saved {num_records} records to: {file_path}")

if __name__ == "__main__":
    generate_scottish_data()