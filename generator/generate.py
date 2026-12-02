import csv
import random
from pathlib import Path
from faker import Faker

Faker.seed(42)
random.seed(42)
fake = Faker()

REGIONS = ["Northeast", "Southeast","Midwest","West"]

out_dir = Path("data/raw")
out_dir.mkdir(parents=True, exist_ok=True)

with open(out_dir / "dealers.csv","w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["dealer_id","dealer_name","region","is_active"])
    for dealer_id in range(1, 21):
        writer.writerow([
            dealer_id,
            fake.company(),
            random.choice(REGIONS),
            random.choice([True,True,True,False]),
    ])