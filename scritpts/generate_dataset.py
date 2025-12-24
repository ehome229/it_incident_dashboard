import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Paramètres généraux
N_INCIDENTS = 3000
start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)

services = ["IT", "Finance", "RH", "Production", "Marketing"]
incident_types = ["Réseau", "Sécurité", "Logiciel", "Matériel", "Accès"]
severities = ["Low", "Medium", "High", "Critical"]
sources = ["User", "Monitoring", "SIEM"]

data = []

for i in range(1, N_INCIDENTS + 1):
    created_date = start_date + timedelta(
        days=random.randint(0, (end_date - start_date).days),
        hours=random.randint(0, 23)
    )

    severity = random.choices(
        severities,
        weights=[40, 30, 20, 10],
        k=1
    )[0]

    # Temps de résolution en fonction de la sévérité
    if severity == "Low":
        resolution_hours = random.randint(1, 8)
    elif severity == "Medium":
        resolution_hours = random.randint(4, 24)
    elif severity == "High":
        resolution_hours = random.randint(12, 72)
    else:
        resolution_hours = random.randint(24, 168)

    resolved_date = created_date + timedelta(hours=resolution_hours)

    data.append({
        "incident_id": i,
        "date_created": created_date,
        "date_resolved": resolved_date,
        "service": random.choice(services),
        "incident_type": random.choice(incident_types),
        "severity": severity,
        "source": random.choice(sources),
        "impacted_users": random.randint(1, 500),
        "resolution_time_hours": resolution_hours,
        "status": "Closed"
    })

# Création du DataFrame
df = pd.DataFrame(data)

# Sauvegarde CSV
df.to_csv("data/raw/it_incidents.csv", index=False)

print("✅ Dataset généré : it_incidents.csv")
print(df.head())
