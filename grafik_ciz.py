import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("grafikler", exist_ok=True)

CSV_PATH = "sonuclar.csv"
df = pd.read_csv(CSV_PATH)

ID_COL = "dosya"
HSV_COL = "hsv_yuzde"
OTSU_COL = "otsu_yuzde"

print("Sutunlar:", list(df.columns))

# 1. X = Y Sacilim Grafigi (etiketsiz, temiz gorunum)
min_val = min(df[HSV_COL].min(), df[OTSU_COL].min())
max_val = max(df[HSV_COL].max(), df[OTSU_COL].max())

plt.figure(figsize=(7, 7))
plt.scatter(df[HSV_COL], df[OTSU_COL], alpha=0.75)
plt.plot([min_val, max_val], [min_val, max_val], "--", color="red", label="x = y")

plt.xlabel("HSV Yuzde (hsv_yuzde)")
plt.ylabel("Otsu Yuzde (otsu_yuzde)")
plt.title("HSV vs. Otsu Karsilastirmasi")
plt.legend()
plt.axis("equal")
plt.tight_layout()
plt.savefig("grafikler/scatter_xy.png", dpi=200)
plt.close()

# 2. Dagilim Grafigi
melted = df.melt(
    id_vars=[ID_COL],
    value_vars=[HSV_COL, OTSU_COL],
    var_name="Yontem",
    value_name="Skor",
)

plt.figure(figsize=(7, 5))
sns.boxplot(data=melted, x="Yontem", y="Skor")
sns.stripplot(data=melted, x="Yontem", y="Skor", color="black", alpha=0.45, size=3)
plt.title("Yontemlere Gore Skor Dagilimi")
plt.tight_layout()
plt.savefig("grafikler/dagilim.png", dpi=200)
plt.close()

# 3. En Iyi ve En Kotu Ornekler Ozeti
en_iyi_hsv = df.nlargest(3, HSV_COL)[[ID_COL, HSV_COL, OTSU_COL]]
en_kotu_hsv = df.nsmallest(3, HSV_COL)[[ID_COL, HSV_COL, OTSU_COL]]
en_iyi_otsu = df.nlargest(3, OTSU_COL)[[ID_COL, HSV_COL, OTSU_COL]]
en_kotu_otsu = df.nsmallest(3, OTSU_COL)[[ID_COL, HSV_COL, OTSU_COL]]

ozet = pd.concat(
    [en_iyi_hsv, en_kotu_hsv, en_iyi_otsu, en_kotu_otsu],
    ignore_index=True,
)
ozet[ID_COL] = ozet[ID_COL].astype(str).str.slice(0, 22)

etiketler = (
    [f"HSV En Iyi #{i+1}" for i in range(3)]
    + [f"HSV En Kotu #{i+1}" for i in range(3)]
    + [f"Otsu En Iyi #{i+1}" for i in range(3)]
    + [f"Otsu En Kotu #{i+1}" for i in range(3)]
)

fig, ax = plt.subplots(figsize=(10, 5))
ax.axis("off")
tbl = ax.table(
    cellText=ozet.round(3).values,
    colLabels=[ID_COL, HSV_COL, OTSU_COL],
    rowLabels=etiketler,
    loc="center",
)
tbl.auto_set_font_size(False)
tbl.set_fontsize(8)
tbl.scale(1, 1.3)
plt.title("En Iyi ve En Kotu Ornekler Ozeti")
plt.tight_layout()
plt.savefig("grafikler/en_iyi_en_kotu.png", dpi=200)
plt.close()

print("Bitti. grafikler/ klasorunu kontrol et.")