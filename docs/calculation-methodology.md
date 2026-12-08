# Calculation methodology

## Rooftop estimate

Rain depth in millimetres multiplied by roof area in square metres gives litres because 1 mm over 1 m² equals 1 litre.

`gross annual potential (L) = roof area (m²) × annual rainfall (mm) × runoff coefficient`

Default coefficients in Java are assumptions by roof type: RCC 0.85, metal 0.90, tile 0.75, asphalt 0.80, green 0.50; unknown roof types use 0.80. Users may supply a coefficient from 0 to 1. The coefficient represents the assumed fraction of rainfall that becomes runoff and is not a measured site value.

`first-flush allowance (L) = roof area (m²) × 1 mm`

The 1 mm event is a simple explicit allowance, not a universal standard and not scaled by number of storms. `net annual estimate = max(0, gross annual potential − first-flush allowance)`. The daily average divides the net annual estimate by 365 and does not imply an even seasonal supply.

When daily demand is given: `annual demand = daily demand × 365`; `potentially available for demand = min(net annual estimate, annual demand)`. This is a theoretical availability cap, not guaranteed savings. The displayed estimate should be interpreted alongside storage, timing, overflow, water quality and actual usage.

## Structures

No construction price is supplied because location, materials, labor and verified rate sources are absent. A storage tank can only be sized in this demo with an assumed storage duration and supplied daily demand; the shown two-day figure is an illustrative sizing heuristic, not a design recommendation. Recharge pit/trench require dimensions, infiltration/soil tests, groundwater separation and local requirements; their capacities are not numerically estimated without those data. Qualified local review is needed before construction.
