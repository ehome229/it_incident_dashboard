import pandas as pd
import numpy as np
import os

# Génération de 100 incidents factices
data = {
    "incident_id": range(1,101),
    "date_created": pd.date_range(start="2025-01-01", periods=100, freq="D"),
    "date_resolved": pd.date_range(start="2025-01-02", periods=100, freq="D"),
    "service": np.random.choice(["IT", "HR", "Finance"], 100),
    "incident_type": np.random.choice(["Bug", "Erreur", "Sécurité"], 100),
    "severity": np.random.choice(["Low","Medium","High","Critical"], 100),
    "source": np.random.choice(["Email","Phone","Portal"], 100),
    "impacted_users": np.random.randint(1,50,100),
    "resolution_time_hours": np.random.randint(1,72,100),
    "status": np.random.choice(["Open","Closed"],100)
}

df = pd.DataFrame(data)

# Créer le dossier raw si besoin
if not os.path.exists("data/raw"):
    os.makedirs("data/raw")

# Sauvegarde CSV factice
df.to_csv("data/raw/it_incidents.csv", index=False)

print("CSV factice créé dans data/raw/it_incidents.csv")
