import rasterio
import numpy as np
import matplotlib.pyplot as plt

path = r"E:\\DTM10_UTM33_20260619\\65m1_1_10m_z33.tif"

with rasterio.open(path) as src:
    data = src.read(1).astype("float32")
    nodata = src.nodata
    print("CRS:", src.crs) # coordinate system, e.g. EPSG:25833
    print("Bounds:", src.bounds) # spatial extent of the raster
    print("Resolution:", src.res)  # pixel size, e.g. 10 m × 10 m
    print("Shape:", src.shape) # rows and columns
    print("NoData:", nodata)  # NoData value

data[data == nodata] = np.nan

plt.figure(figsize=(8, 8))
plt.imshow(data, cmap="terrain")
plt.colorbar(label="Elevation (m)")
plt.title("DTM10 elevation")
plt.axis("off")
plt.savefig("dtm10_preview.png", dpi=200, bbox_inches="tight")
plt.show()