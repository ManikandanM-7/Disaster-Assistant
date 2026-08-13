import os
import numpy as np
import pandas as pd
import random
from datetime import datetime, timedelta

def generate_disaster_data(num_records: int = 600) -> pd.DataFrame:
    """
    Generate synthetic disaster dataset.
    """
    disaster_types = ['Earthquake', 'Flood', 'Cyclone', 'Fire', 'Landslide', 'Tsunami', 'Drought', 'Industrial Accident']
    
    locations = {
        'Earthquake': ['Tokyo, Japan', 'San Francisco, USA', 'Istanbul, Turkey', 'Tehran, Iran', 'Jakarta, Indonesia'],
        'Flood': ['Dhaka, Bangladesh', 'Jakarta, Indonesia', 'Manila, Philippines', 'Mumbai, India', 'New Orleans, USA'],
        'Cyclone': ['Miami, USA', 'Havana, Cuba', 'Taipei, Taiwan', 'Hong Kong', 'Brisbane, Australia'],
        'Fire': ['Sydney, Australia', 'Los Angeles, USA', 'Athens, Greece', 'Cape Town, South Africa', 'Lisbon, Portugal'],
        'Landslide': ['La Paz, Bolivia', 'Caracas, Venezuela', 'Kathmandu, Nepal', 'Bogota, Colombia', 'Quito, Ecuador'],
        'Tsunami': ['Sendai, Japan', 'Phuket, Thailand', 'Banda Aceh, Indonesia', 'Hilo, USA', 'Chennai, India'],
        'Drought': ['Cape Town, South Africa', 'Nairobi, Kenya', 'Addis Ababa, Ethiopia', 'Los Angeles, USA', 'Sao Paulo, Brazil'],
        'Industrial Accident': ['Bhopal, India', 'Chernobyl, Ukraine', 'Fukushima, Japan', 'Texas City, USA', 'Seveso, Italy']
    }
    
    templates = {
        'Earthquake': [
            "A magnitude {mag} earthquake struck {location} causing {damage_desc}. Buildings {building_impact}. Emergency services {response_desc}.",
            "Tremors of magnitude {mag} were felt in {location}. {damage_desc} occurred in the region. {building_impact}. {response_desc}.",
            "A massive {mag} earthquake devastated {location}. {damage_desc}. {building_impact}. Rescue teams {response_desc}."
        ],
        'Flood': [
            "Heavy rainfall led to severe flooding in {location}. {damage_desc}. {building_impact}. Emergency teams {response_desc}.",
            "Flash floods swept through {location} causing {damage_desc}. Properties were {building_impact}. {response_desc}.",
            "Rising river levels inundated {location}. {damage_desc}. {building_impact}. Local authorities {response_desc}."
        ],
        'Cyclone': [
            "Category {cat} cyclone hit {location} with winds reaching {wind} km/h. {damage_desc}. {building_impact}. {response_desc}.",
            "Powerful cyclone slammed into {location}. {damage_desc}. {building_impact}. Authorities {response_desc}.",
            "Hurricane force winds battered {location}. {damage_desc}. {building_impact}. {response_desc}."
        ],
        'Fire': [
            "A massive wildfire spread across {location}. {damage_desc}. {building_impact}. Firefighters {response_desc}.",
            "Forest fires engulfed areas near {location}. {damage_desc}. {building_impact}. Air drops {response_desc}.",
            "Uncontrollable blaze destroyed parts of {location}. {damage_desc}. {building_impact}. Emergency crews {response_desc}."
        ],
        'Landslide': [
            "Heavy rains triggered a massive landslide in {location}. {damage_desc}. {building_impact}. Rescue workers {response_desc}.",
            "Mudslides buried parts of {location}. {damage_desc}. {building_impact}. Local teams {response_desc}.",
            "A catastrophic landslide swept away homes in {location}. {damage_desc}. {building_impact}. Search and rescue {response_desc}."
        ],
        'Tsunami': [
            "A towering tsunami wave crashed into {location}. {damage_desc}. {building_impact}. Coastal communities {response_desc}.",
            "Coastal flooding from a tsunami hit {location}. {damage_desc}. {building_impact}. Evacuations {response_desc}.",
            "Tsunami alerts triggered in {location} after massive waves. {damage_desc}. {building_impact}. Emergency responders {response_desc}."
        ],
        'Drought': [
            "Severe drought conditions in {location} led to {damage_desc}. Agriculture {building_impact}. Aid organizations {response_desc}.",
            "Prolonged dry spell devastated {location}. {damage_desc}. Crops {building_impact}. Government {response_desc}.",
            "Water scarcity crisis hit {location}. {damage_desc}. Local economy {building_impact}. Relief efforts {response_desc}."
        ],
        'Industrial Accident': [
            "A chemical plant explosion rocked {location}. {damage_desc}. Nearby structures {building_impact}. Hazmat teams {response_desc}.",
            "Toxic leak reported in {location}. {damage_desc}. Industrial facilities {building_impact}. Authorities {response_desc}.",
            "Massive industrial fire broke out in {location}. {damage_desc}. Buildings {building_impact}. Emergency services {response_desc}."
        ]
    }
    
    mags = ['5.5', '6.2', '7.1', '8.0', '4.9', '6.8']
    cats = ['1', '2', '3', '4', '5']
    winds = ['120', '150', '200', '250', '180']
    damage_descs = ['widespread destruction', 'minor damages', 'catastrophic losses', 'severe infrastructural damage', 'moderate disruptions']
    building_impacts = ['were completely leveled', 'sustained minor cracks', 'collapsed', 'were partially destroyed', 'remained mostly intact']
    response_descs = ['were deployed immediately', 'are struggling to reach affected areas', 'have set up relief camps', 'are conducting search operations', 'are on standby']
    
    data = []
    start_date = datetime(2010, 1, 1)
    
    for i in range(num_records):
        disaster_type = random.choice(disaster_types)
        location = random.choice(locations[disaster_type])
        template = random.choice(templates[disaster_type])
        
        desc = template.format(
            location=location,
            mag=random.choice(mags),
            cat=random.choice(cats),
            wind=random.choice(winds),
            damage_desc=random.choice(damage_descs),
            building_impact=random.choice(building_impacts),
            response_desc=random.choice(response_descs)
        )
        
        severity = random.randint(1, 5)
        mean_cas = severity * 50
        cas = max(0, int(np.random.normal(mean_cas, mean_cas/2)))
        affected = cas * random.randint(10, 100)
        loss = round(np.random.uniform(1.0, severity * 100.0), 2)
        response_time = round(np.random.uniform(0.5, 48.0 / severity), 1)
        days_offset = random.randint(0, 5000)
        date = start_date + timedelta(days=days_offset)
        
        data.append({
            'id': f"DIS-{1000+i}",
            'description': desc,
            'disaster_type': disaster_type,
            'severity': severity,
            'location': location,
            'casualties': cas,
            'affected_people': affected,
            'economic_loss': loss,
            'date': date,
            'response_time': response_time
        })
        
    df = pd.DataFrame(data)
    
    # Introduce NaNs for data cleaning demo (5-8%)
    for col in ['casualties', 'economic_loss', 'response_time']:
        mask = np.random.rand(len(df)) < 0.07
        df.loc[mask, col] = np.nan
        
    return df

if __name__ == '__main__':
    print("Generating disaster dataset...")
    df = generate_disaster_data(600)
    
    # Ensure data directory exists
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(root_dir, 'data')
    os.makedirs(data_dir, exist_ok=True)
    
    csv_path = os.path.join(data_dir, 'disaster_dataset.csv')
    df.to_csv(csv_path, index=False)
    
    print(f"Dataset saved to {csv_path}")
    print("\nDataset Summary Statistics:")
    print("-" * 30)
    print(df.describe())
    print("\nMissing Values:")
    print("-" * 30)
    print(df.isnull().sum())
