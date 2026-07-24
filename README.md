"""
make_raw_dataset.py
------------------------------------------------------------------
Project 1 : Data Cleaning & Preparation - DecodeLabs Industrial Training Kit

The supplied workbook is already clean, which leaves nothing to clean. A
cleaning project needs a dirty input. This script takes the clean source and
deliberately injects the exact families of mess the brief asks us to fix -
missing values, duplicate records, and inconsistent formats - then saves the
result as data/raw_orders_messy.csv.

Every corruption is seeded (random_state = 42) so the messy file is identical
on every run and the cleaning pipeline can be graded against a known truth.
This is a standard technique: to prove you can clean data, you first
manufacture controlled, documented dirt.

Run from the project root:
    python scripts/make_raw_dataset.py
------------------------------------------------------------------
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "Dataset_for_Data_Analytics.xlsx"
RAW_OUT = ROOT / "data" / "raw_orders_messy.csv"

SEED = 42


def main() -> None:
    rng = np.random.default_rng(SEED)
    df = pd.read_excel(SOURCE)
    df["Date"] = pd.to_datetime(df["Date"])
    n = len(df)
    print(f"Loaded clean source: {n:,} rows")

    # --- 1. MISSING VALUES ------------------------------------------------
    # Punch holes in a few columns at realistic rates. CouponCode already has
    # genuine gaps; we add more to Quantity, UnitPrice and ShippingAddress.
    for col, frac in [("Quantity", 0.05), ("UnitPrice", 0.05),
                      ("ShippingAddress", 0.04), ("PaymentMethod", 0.03)]:
        idx = rng.choice(n, size=int(n * frac), replace=False)
        df.loc[idx, col] = np.nan
    print("Injected missing values into Quantity, UnitPrice, ShippingAddress, PaymentMethod.")

    # --- 2. INCONSISTENT DATE FORMATS -------------------------------------
    # Convert every date to text, then rewrite a third of them into other
    # common human formats so the column becomes mixed-format text.
    date_str = df["Date"].dt.strftime("%Y-%m-%d")
    mixed = date_str.copy()
    third = rng.choice(n, size=int(n * 0.33), replace=False)
    half = third[: len(third) // 2]
    other = third[len(third) // 2:]
    mixed.loc[half] = df["Date"].dt.strftime("%d/%m/%Y").loc[half]      # 04/01/2023
    mixed.loc[other] = df["Date"].dt.strftime("%m-%d-%Y").loc[other]    # 01-04-2023
    df["Date"] = mixed
    print("Rewrote 33% of dates into mixed formats (dd/mm/yyyy, mm-dd-yyyy).")

    # --- 3. MESSY TEXT: casing and whitespace -----------------------------
    # Same product typed five different ways, plus stray spaces. This is the
    # classic 'Bangalore / bangalore / BLR' problem from the brief.
    def scramble_case(val, i):
        if not isinstance(val, str):
            return val
        style = i % 5
        if style == 0:
            return val.upper()
        if style == 1:
            return val.lower()
        if style == 2:
            return f"  {val} "          # padded with whitespace
        if style == 3:
            return val.title()
        return val                       # some left correct

    df["Product"] = [scramble_case(v, i) for i, v in enumerate(df["Product"])]
    df["OrderStatus"] = [scramble_case(v, i + 2) for i, v in enumerate(df["OrderStatus"])]
    print("Scrambled casing and padded whitespace on Product and OrderStatus.")

    # --- 4. NUMERIC PRECISION NOISE ---------------------------------------
    # Give TotalPrice long floating tails so 'round to 2 decimals' has work.
    noise = rng.normal(0, 0.0007, size=n)
    df["TotalPrice"] = (df["TotalPrice"] + noise).round(6)
    print("Added sub-cent floating noise to TotalPrice.")

    # --- 5. DUPLICATE ROWS ------------------------------------------------
    # Copy 40 real orders verbatim and append them. Same OrderID twice = an
    # inflated transaction count, exactly the Phase 2 'integrity audit' case.
    dup_idx = rng.choice(n, size=40, replace=False)
    duplicates = df.iloc[dup_idx].copy()
    df = pd.concat([df, duplicates], ignore_index=True)
    print(f"Appended 40 duplicate rows -> {len(df):,} total rows.")

    # Shuffle so the duplicates are not all sitting at the bottom.
    df = df.sample(frac=1.0, random_state=SEED).reset_index(drop=True)

    RAW_OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(RAW_OUT, index=False)
    print(f"\nSaved messy raw dataset: {RAW_OUT}")
    print(f"  Rows           : {len(df):,}")
    print(f"  Missing cells  : {df.isna().sum().sum():,}")
    print(f"  Duplicate rows : {df.duplicated().sum():,}")


if __name__ == "__main__":
    main()
