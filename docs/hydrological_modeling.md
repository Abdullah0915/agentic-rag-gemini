# Hydrological Modelling

## Purpose
Hydrological models represent how precipitation becomes evaporation, soil moisture, groundwater recharge and streamflow. They are used for flood forecasting, water allocation, climate-change impact studies and designing interventions.

## Model types
- Lumped models treat a catchment as one unit with averaged parameters (for example the GR4J and HBV models).
- Semi-distributed models split a basin into sub-basins or hydrological response units (for example SWAT and HEC-HMS).
- Fully distributed models solve processes on a grid of cells, using spatial data on elevation, soil and land cover (for example Wflow, MIKE SHE and ParFlow).

## Wflow and HydroMT
Wflow is an open-source, grid-based distributed hydrological model developed by Deltares. The wflow_sbm concept represents snow, glaciers, interception, soil water using a simple bucket model, lateral subsurface flow and kinematic-wave river routing. HydroMT is a Python tool that builds model inputs automatically from global datasets such as MERIT Hydro (elevation and flow direction), SoilGrids (soil properties) and ESA WorldCover (land cover).

## Forcing data
Models need meteorological forcing. Common sources are ERA5 reanalysis (hourly, about 31 km), CHIRPS rainfall (0.05 degree, daily, satellite plus station data) and downscaled climate projections such as CMIP6 for future scenarios (for example SSP2-4.5 and SSP5-8.5).

## Calibration and validation
Parameters are adjusted so simulated discharge matches observations. Tools such as PEST perform automated parameter estimation. Performance is reported with metrics:
- Nash-Sutcliffe Efficiency (NSE): 1 is perfect; values above 0.5 are often considered satisfactory for monthly flow.
- Kling-Gupta Efficiency (KGE): combines correlation, bias and variability; 1 is perfect.
- Percent bias (PBIAS): average tendency to over- or under-estimate flow.
Calibration uses one period and validation an independent period (split-sample test).

## Uncertainty
Uncertainty comes from forcing data, model structure, parameters and observed data. Ensemble runs and multiple climate models are used to represent it.
