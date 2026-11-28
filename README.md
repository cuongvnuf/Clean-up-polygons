 Cleaner Polygons for EUDR (QGIS Plugin)
*A Tool for Standardizing and Cleaning Farm/Plot Geometry and Data for EUDR Compliance*

[![QGIS](https://img.shields.io/badge/QGIS-3.22--4.x-brightgreen.svg)](https://qgis.org/)
[![Python](https://img.shields.io/badge/Python-3.9--3.12-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-GPLv3-orange.svg)](LICENSE)
[![Forest Trends](https://img.shields.io/badge/Sponsor-Forest%20Trends-success.svg)](https://www.forest-trends.org/)

---

> <div align="center">
>
> ### **TOOL SPONSORED BY FOREST TRENDS** 🌟
> *(Project: Management & Standardization of Coffee Farm/Plot Data — Son La Province)*
> **Author:** **Nguyen Trong Cuong** — Email: [cuongnt@vnuf.edu.vn](mailto:cuongnt@vnuf.edu.vn)
> *Vietnam National University of Forestry (VNUF)*
>
> </div>


  INTRODUCTION

Under the stringent requirements of the **European Union Deforestation Regulation (EUDR)**, boundary data for agricultural and forestry plots (such as those for coffee, rubber, or timber)—collected in the field via GPS devices or mobile phones—must meet the following criteria:
1. **100% Single Polygon**: Each plot must be represented as a single, independent, and closed polygon. ...boundaries, with no `MultiPolygon` features or stray, fragmented sliver polygons.
2. **0 Duplicates**: No two records occupy the exact same land parcel.
3. **0 Overlaps**: No artificial boundary disputes between adjacent plots that would otherwise inflate the actual total area.
4. **0 Geometric Errors (Valid Geometry)**: Fully compliant with both **GEOS** and **QGIS Internal Validator** standards (no self-intersecting "figure-eights," duplicate vertices, sharp spikes, or unintended gaps/holes).
5. **Attribute & Planting Year Standardization**: Planting years (Column 11) are accurately standardized to serve as a temporal benchmark for EUDR deforestation assessments.

**Cleaner polygons for EUDR** is a specialized GIS plugin for **QGIS 3 & QGIS 4 (Windows / macOS)** designed to resolve all the aforementioned issues in a **single pass**.

---

##  BREAKTHROUGH FEATURES IN VERSION v3.0

1. **Multi-Pass Convergence Loop:** Automatically resolves complex, chained overlaps (e.g., $A \rightarrow B \rightarrow C$) through up to 5 consecutive convergence iterations, bringing the overlapping area down to **exactly 0.0000 ha**. 2. **Winner Buffered Difference:** Employs boundary trimming with a differential safety buffer ($1\text{ mm} \rightarrow 4\text{ mm}$), effectively eliminating "sliver" artifacts (down to $10^{-11}\text{ m}$ scale) and preventing re-emergence of overlaps during coordinate system transformations (UTM $\leftrightarrow$ WGS84).
3. **Smart Hole Protection:** Automatically seals minor gaps/voids ($< 10\text{ m}^2$) created during boundary trimming, while strictly preserving valid internal voids—such as plots belonging to other landholders situated entirely within the boundary.
4. **"Strategy 7" (Threshold-based Overlap Filtering):**
- Automatically trims minor overlaps falling within a defined range ($[\text{Min m}^2 \div \text{Max \% of the smaller plot}]$), typically caused by GPS snapping errors. 
- Retains 100% of significant overlaps (exceeding the "Max %" threshold relative to the smaller plot)—without merging or trimming—and exports them to a dedicated layer (`*_Overlap_Lon_GiuNguyen_CanKiemTra`) for manual review by land administration officials.
5. **MultiPolygon to Single Polygon Conversion:** Offers three flexible modes to automatically filter out "sliver" fragments while isolating substantial, legitimate land parcels ($\ge 50\text{ m}^2$) into independent, single-polygon features.
6. **Intelligent Duplicate Filtering:** Uses a scoring algorithm to select the most complete record (prioritizing those with valid planting-year data) and automatically populates missing attributes in the retained record using data from the discarded duplicates. ---

## 🛠️ PROJECT DIRECTORY STRUCTURE

```
Cleaner-polygons-for-EUDR/
├── README.md                                          # General project overview
├── LICENSE                                            # GPL-3.0 License
├── .gitignore                                         # Configuration to exclude junk files and irrelevant data
├── HuongDan_ChiTiet_Tab2_HinhHoc_Duplicate_Overlap.md # Detailed guide for Tab 2 (Geometry: Duplicates & Overlaps)
└── QGIS_Plugin/
├── cleaner_polygons_for_eudr/                     # QGIS Plugin source code (Package)
│   ├── metadata.txt                               # Standard QGIS plugin metadata
│   ├── __init__.py                                # Entry point
│   ├── dlvt_cleaner_plugin.py                     # Manages Toolbar, Menu, and QSettings
│   ├── icon.svg                                   # Plugin vector icon
│   ├── core/                                      # Geometry Engine, Attribute Cleaner, Exporter
│   ├── ui/                                        # PyQt interface (5 dedicated tabs)
│   ├── processing/                                # Processing Toolbox Provider & Algorithms
│   └── docs/                                      # Integrated offline documentation
└── CaiDat_Plugin_Vao_QGIS.bat                     # 1-click script for installation and automatic activation

on Windows
```

---

 INSTALLATION GUIDE FOR QGIS

Method 1: Install directly from a `.zip` file (Recommended for both Windows & macOS)
1. Download the `cleaner_polygons_for_eudr.zip` file from the [Releases](https://github.com/cuongvnuf/Cleaner-polygons-for-EUDR/releases) section.
2. Open **QGIS** (version 3.22 or higher).
3. Go to the **Plugins** menu $\rightarrow$ **Manage and Install Plugins...**
4. Select the **Install from ZIP** tab $\rightarrow$ Browse for and select the `cleaner_polygons_for_eudr.zip` file $\rightarrow$ Click **Install Plugin**.
5. The tool icon will appear on the toolbar, and it will also be accessible via the **Vector** menu $\rightarrow$ **Cleaner polygons for EUDR**.

Method 2: Quick 1-Click installation (Windows only)
- Double-click the `CaiDat_Plugin_Vao_QGIS.bat` file located in the `QGIS_Plugin/` folder. The script will automatically copy the source code into your QGIS profile and enable the plugin to load automatically with QGIS.

  LICENSE & SPONSORSHIP

* **Sponsorship:** This tool is sponsored by **Forest Trends**.
* **Author:** **Nguyen Trong Cuong** — Lecturer / Expert in GIS, Remote Sensing, and Cartography at the Vietnam National University of Forestry (VNUF). Email: `cuongnt@vnuf.edu.vn`.
* **License:** Open-source under the [GNU General Public License v3.0](LICENSE).
