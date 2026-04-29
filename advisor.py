import pandas as pd

# Expanded dataset (covers all regions & seasons)
data = pd.DataFrame([
    # Winter
    {"crop":"Wheat","season":"Winter","region":"North","price":2200,"yield":30,"cost":30000,"market":"Delhi"},
    {"crop":"Barley","season":"Winter","region":"West","price":1800,"yield":22,"cost":18000,"market":"Rajasthan"},
    {"crop":"Mustard","season":"Winter","region":"East","price":2000,"yield":25,"cost":20000,"market":"Bihar"},

    # Monsoon
    {"crop":"Rice","season":"Monsoon","region":"East","price":2000,"yield":35,"cost":28000,"market":"Kolkata"},
    {"crop":"Cotton","season":"Monsoon","region":"West","price":2100,"yield":28,"cost":25000,"market":"Gujarat"},
    {"crop":"Soybean","season":"Monsoon","region":"Central","price":1900,"yield":30,"cost":22000,"market":"MP"},

    # Summer
    {"crop":"Maize","season":"Summer","region":"Central","price":1800,"yield":25,"cost":20000,"market":"MP"},
    {"crop":"Bajra","season":"Summer","region":"West","price":1700,"yield":20,"cost":15000,"market":"Rajasthan"},
    {"crop":"Groundnut","season":"Summer","region":"South","price":2100,"yield":27,"cost":23000,"market":"AP"},
])


# ---------------- Recommendation ----------------
def recommend(season, region):
    df = data[(data["season"] == season) & (data["region"] == region)]

    # fallback 1: same season
    if df.empty:
        df = data[data["season"] == season]

    # fallback 2: full data
    if df.empty:
        df = data

    return df


# ---------------- Best Crop ----------------
def best(season, region):
    df = recommend(season, region).copy()

    # Profit calculation
    df["profit"] = df["price"] * df["yield"] - df["cost"]

    # Score (simple AI-like logic)
    df["score"] = df["profit"] + (df["yield"] * 10)

    best_crop = df.sort_values(by="score", ascending=False).iloc[0]

    return best_crop