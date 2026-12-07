# Business case and value assessment

> Independent portfolio simulation. Client: Atlas Harbor Financial (fictional). Synthetic data only. Snapshot revision: 8. Targets and financial assumptions are illustrative; calculated results are not client outcomes.

## Explicit assumptions
| assumption | value |
| --- | --- |
| adoption_fraction | 0.6 |
| analysts | 20 |
| annual_operating_cost | 12000 |
| current_minutes | 30 |
| hourly_cost | 75 |
| implementation_cost | 90000 |
| realization_fraction | 0.5 |
| searches_per_week | 5 |
| target_minutes | 15 |

Formula: analysts × searches/week × 48 weeks × max(current−target minutes,0)/60 × adoption × realization × hourly cost. Net annual value subtracts operating cost; year-one value also subtracts implementation. No regulatory fines, customer revenue or DQ savings are monetized.

| result | value |
| --- | --- |
| annual_hours_capacity | 360.0 |
| annual_gross_capacity_value | 27000.0 |
| annual_net_capacity_value | 15000.0 |
| year_one_net_value | -75000.0 |
| roi_percent | -83.33 |
| payback_years | 6.0 |
| cash_savings_claimed | False |
| basis | Illustrative capacity value, not realized cash savings. 48 working weeks; no double-counted quality or compliance benefits. |

This is an undiscounted planning model, not NPV, a guarantee or measured financial performance.

