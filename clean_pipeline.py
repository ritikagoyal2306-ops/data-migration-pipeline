import pandas as pd

# ── 1. EXTRACT ────────────────────────────────────────────
df = pd.read_csv("messy_orders.csv")

print("=== RAW DATA (before cleaning) ===")
print(df)
print()

# ── 2. TRANSFORM ──────────────────────────────────────────

# Fix date: "20-Jan-24" string → proper date
df["order_date"] = pd.to_datetime(df["ord_dt"], format="%d-%b-%y", errors="coerce")

# Fix amount: remove "$" → convert to number
df["amount"] = df["amt"].str.replace("$", "", regex=False).astype(float)

# Decode status codes → readable words
status_map = {"P": "pending", "C": "completed", "X": "cancelled", "H": "hold"}
df["status"] = df["status_cd"].map(status_map)

# Normalize region: strip spaces + lowercase
df["region"] = df["region"].str.strip().str.lower()

# Rename columns
df = df.rename(columns={"order_id": "id", "cust_nm": "customer_name"})

# Drop old messy columns
df = df.drop(columns=["ord_dt", "amt", "status_cd"])

# Drop rows where critical fields are missing
df = df.dropna(subset=["id", "order_date", "amount"])

# ── 3. LOAD ───────────────────────────────────────────────
df.to_csv("clean_orders.csv", index=False)

print("=== CLEAN DATA (after migration) ===")
print(df)
print()
print("✓ Done! clean_orders.csv created.")