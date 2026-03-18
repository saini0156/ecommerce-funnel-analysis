import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()
random.seed(42)
np.random.seed(42)

# ── CONFIG ──────────────────────────────────────────────────
NUM_USERS   = 10000
START_DATE  = datetime(2024, 1, 1)
END_DATE    = datetime(2024, 3, 31)

DEVICES  = ['mobile', 'desktop', 'tablet']
SOURCES  = ['organic', 'paid_ads', 'social', 'email', 'direct']
COUNTRIES = ['US', 'UK', 'India', 'Germany', 'Australia', 'Canada']

# Drop-off probabilities at each stage
# (what % of users from previous stage continue)
STAGE_PROBS = {
    'signup':      0.49,   # 49% of visitors sign up
    'add_to_cart': 0.55,   # 55% of signups add to cart
    'checkout':    0.32,   # 32% of add-to-cart start checkout
    'purchase':    0.37,   # 37% of checkouts complete purchase
}

# ── GENERATE USERS ───────────────────────────────────────────
def random_date(start, end):
    return start + timedelta(seconds=random.randint(0, int((end-start).total_seconds())))

rows = []

for user_num in range(NUM_USERS):
    user_id  = f"U{str(user_num+1).zfill(5)}"
    device   = random.choices(DEVICES,   weights=[50, 40, 10])[0]
    source   = random.choices(SOURCES,   weights=[30, 25, 25, 10, 10])[0]
    country  = random.choices(COUNTRIES, weights=[35, 15, 20, 10, 10, 10])[0]
    visit_dt = random_date(START_DATE, END_DATE)

    # Every user visits (stage 1)
    rows.append({
        'user_id':    user_id,
        'event':      'visit',
        'timestamp':  visit_dt,
        'device':     device,
        'source':     source,
        'country':    country,
    })

    # Each subsequent stage has a drop-off probability
    current_time = visit_dt
    stages_after_visit = ['signup', 'add_to_cart', 'checkout', 'purchase']

    for stage in stages_after_visit:
        # Adjust probability based on device (mobile converts worse)
        prob = STAGE_PROBS[stage]
        if device == 'mobile':  prob *= 0.75
        if device == 'tablet':  prob *= 0.90
        if source == 'email':   prob *= 1.30   # email converts better
        if source == 'social':  prob *= 0.70   # social converts worse

        if random.random() < prob:
            current_time += timedelta(minutes=random.randint(2, 60))
            rows.append({
                'user_id':   user_id,
                'event':     stage,
                'timestamp': current_time,
                'device':    device,
                'source':    source,
                'country':   country,
            })
        else:
            break  # user dropped off, stop here

df = pd.DataFrame(rows)
df.to_csv('events.csv', index=False)
print(f"Generated {len(df)} events for {NUM_USERS} users")
print(df['event'].value_counts())