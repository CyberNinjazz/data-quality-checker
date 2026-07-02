#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jul  1 14:37:33 2026

@author: shannonstorts
"""

# %%

# Imports


import pandas as pd

from pathlib import Path


# %%
project_root = Path(__file__).resolve().parents[1]


data_file = project_root/"data"/ "sample_customers.csv"

df = pd.read_csv(data_file)

print (df)

# %%
print()
print("Data Quality Report")
print("-" * 25)
print()

print(df.shape)
print()

print(df.head())
print()
print()
print(df.dtypes)
print()
print(df.isna().sum())

# %%

print(df.duplicated().sum())

duplicate_rows = df[df.duplicated()]
print(duplicate_rows)

clean_df = df.drop_duplicates()

# %%

print(clean_df)














































