# Dataset Description - Sugarcane Irrigation Prediction

The dataset contains daily sensor readings from sugarcane fields.

| Column            | Type    | Description                              |
|-------------------|---------|------------------------------------------|
| field_id          | text    | ID of the field                          |
| date              | date    | Date of the reading                      |
| soil_moisture     | float   | Soil moisture in percent (%)             |
| soil_temp         | float   | Soil temperature in °C                   |
| air_temp          | float   | Air temperature in °C                    |
| humidity          | integer | Relative humidity in percent (%)         |
| rainfall          | float   | Rainfall in mm                           |
| crop_stage        | text    | Germination / Tillering / Grand Growth / Maturity |
| irrigation_needed | text    | Target column - Yes / No                 |

**Target:** `irrigation_needed`

**Source:** Collected from soil moisture sensors and a local weather station
(sample data used for this practical).
