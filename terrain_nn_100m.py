import matplotlib
matplotlib.use("Agg")

import rasterio
import numpy as np
import matplotlib.pyplot as plt

path = "/mnt/e/DTM10_UTM33_20260619/northern_norway_dtm100_preview.tif"

with rasterio.open(path) as src:
    data = src.read(1).astype("float32")
    nodata = src.nodata
    print("CRS:", src.crs)
    print("Bounds:", src.bounds)
    print("Resolution:", src.res)
    print("Shape:", src.shape)

data[data == nodata] = np.nan

plt.figure(figsize=(10, 10))
plt.imshow(data, cmap="terrain")
plt.colorbar(label="Elevation (m)")
plt.title("Northern Norway DTM100 Preview")
plt.axis("off")
plt.savefig("northern_norway_dtm100_preview.png", dpi=200, bbox_inches="tight")
plt.close()

print("Saved: northern_norway_dtm100_preview.png")