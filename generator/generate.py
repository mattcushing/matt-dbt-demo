import csv
import random
from datetime import date, timedelta
from pathlib import Path
from faker import Faker

Faker.seed(42)
random.seed(42)
fake = Faker()

DAY = 1
BATCH_DATE = date(2026,1,1) + timedelta(days=DAY - 1)

REGIONS = ["Northeast", "Southeast","Midwest","West"]
PRODUCTS = ["Powertrain Warranty","Tire and Wheel","GAP","Appearance Protection"]
STATUSES = ["pending", "inforce","canceled","voided"]
STATUS_WEIGHTS = [40,50,7,3]

REPO_ROOT= Path(__file__).resolve().parent.parent
out_dir = REPO_ROOT / "data" / "raw" / f"day_{DAY:02d}" #Path(f"data/raw/day_{DAY:02d}")
out_dir.mkdir(parents=True, exist_ok=True)

# dealers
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

# contracts
with open(out_dir / "contracts.csv","w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "contract_id", "dealer_id", "product","price",
        "start_date", "status", "status_changed_at",
    ])
    for contract_id in range(1, 201):
        start = BATCH_DATE - timedelta(days=random.randint(0,60))
        changed = min(start + timedelta(days=random.randint(0,5)), BATCH_DATE)
        writer.writerow([
            contract_id,
            random.randint(1,20),
            random.choice(PRODUCTS),
            round(random.uniform(300, 3000), 2),
            start,
            random.choices(STATUSES, weights=STATUS_WEIGHTS)[0],
            changed,
        ])