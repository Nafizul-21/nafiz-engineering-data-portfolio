# Data dictionary

The dataset contains a timestamp, one target variable and 27 predictors. Temperatures are in degrees Celsius, relative humidity in percent, energy in watt-hours (Wh), wind speed in metres per second (m/s), visibility in kilometres (km), and atmospheric pressure in mm Hg.

| Column | Meaning |
|---|---|
| `date` | Date and time of the observation |
| `Appliances` | Target: appliance energy use (Wh) |
| `lights` | Energy use of light fixtures (Wh) |
| `T1` / `RH_1` | Kitchen temperature (°C) / humidity (%) |
| `T2` / `RH_2` | Living-room temperature / humidity |
| `T3` / `RH_3` | Laundry-room temperature / humidity |
| `T4` / `RH_4` | Office temperature / humidity |
| `T5` / `RH_5` | Bathroom temperature / humidity |
| `T6` / `RH_6` | Outdoor temperature / humidity (north side of building) |
| `T7` / `RH_7` | Ironing-room temperature / humidity |
| `T8` / `RH_8` | Teenager-room temperature / humidity |
| `T9` / `RH_9` | Parents' room temperature / humidity |
| `T_out` | Outdoor temperature from the weather station (°C) |
| `Press_mm_hg` | Atmospheric pressure (mm Hg) |
| `RH_out` | Outdoor relative humidity (%) |
| `Windspeed` | Wind speed (m/s) |
| `Visibility` | Visibility (km) |
| `Tdewpoint` | Dew point temperature (°C) |
| `rv1`, `rv2` | Random variables included in the original dataset |

**Source:** Candanedo, L. (2017). *Appliances Energy Prediction*. UCI Machine Learning Repository. https://doi.org/10.24432/C5VC8G. The UCI record provides the full variable descriptions.
