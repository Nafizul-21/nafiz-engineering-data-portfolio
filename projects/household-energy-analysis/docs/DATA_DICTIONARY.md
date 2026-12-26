# Data dictionary

The original source file has 29 columns: a timestamp, 27 measured explanatory variables and one target. Temperatures are in degrees Celsius (°C), relative humidity in percent (%), energy per ten-minute observation in watt-hours (Wh), wind speed in metres per second (m/s), visibility in kilometres (km), and atmospheric pressure in mm Hg.

| Column(s) | Meaning |
|---|---|
| `date` | Date and time of the observation |
| `Appliances` | Target: appliance energy use (Wh per ten-minute interval) |
| `lights` | Energy use of light fixtures (Wh per ten-minute interval) |
| `T1`, `RH_1` | Kitchen temperature (°C) and humidity (%) |
| `T2`, `RH_2` | Living-room temperature and humidity |
| `T3`, `RH_3` | Laundry-room temperature and humidity |
| `T4`, `RH_4` | Office temperature and humidity |
| `T5`, `RH_5` | Bathroom temperature and humidity |
| `T6`, `RH_6` | Outdoor temperature and humidity (north side of the building) |
| `T7`, `RH_7` | Ironing-room temperature and humidity |
| `T8`, `RH_8` | Teenager-room temperature and humidity |
| `T9`, `RH_9` | Parents' room temperature and humidity |
| `T_out` | Outdoor temperature from the weather station (°C) |
| `Press_mm_hg` | Atmospheric pressure (mm Hg) |
| `RH_out` | Outdoor relative humidity (%) |
| `Windspeed` | Wind speed (m/s) |
| `Visibility` | Visibility (km) |
| `Tdewpoint` | Dew point temperature (°C) |
| `rv1`, `rv2` | Random variables included in the original dataset |

**Source:** Candanedo, L. (2017). *Appliances Energy Prediction*. UCI Machine Learning Repository. https://doi.org/10.24432/C5VC8G. See the [official variable descriptions](https://archive.ics.uci.edu/dataset/374/appliances-energy-prediction).
