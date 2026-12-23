# Off-Grid Solar PV System Sizing

Sizing of a stand-alone photovoltaic system with batteries for a house near Tunis, Tunisia. It includes a step-by-step hand calculation, a Python version of the method and a PVsyst simulation.

Lab work, ESPRIT, 2026/2027.

**[Read the full report (PDF)](docs/project-report.pdf)**

## Hand calculation results

| Item | Result |
|---|---|
| Daily consumption | 23.7 kWh |
| PV array | 32 modules of 340 Wp, 10.9 kWp |
| Battery bank | 36 gel batteries, 48 V, 1,800 Ah |
| Charge controllers | 3 MPPT controllers of 100 A |
| Inverter | 4 kVA, pure sine, 230 V |

![Battery bank wiring](docs/images/battery-wiring.png)

## PVsyst simulation

The simulated case is smaller: 18.1 kWh per day, 8 kWp and 16 batteries.

- 99.5% of the annual load is supplied
- 33 kWh is missing over the year, mostly in December
- 5,452 kWh is unused because the battery is full

![Monthly energy](docs/images/monthly-energy.png)

## Run the calculation

Python 3 is enough, with no extra library:

```
python pv_sizing.py
```

Change the `LOADS` table in the script to size another house.

## Limits

- The simulation and the hand calculation use different loads, so one does not validate the other
- The refrigerator is counted at full power for 24 hours, which oversizes the system
- Cables, protection devices and module voltage limits still have to be checked with datasheets

## Repository structure

```
pv_sizing.py              Sizing calculation
data/                     Loads and monthly simulation results (CSV)
docs/project-report.pdf   Full report
docs/images/              Figures
```

## Tools

PVsyst 7.2.6 (evaluation version), Python

## Contact

Chagwey Eslem, electromechanical engineering student at ESPRIT, Tunisia

[github.com/EslemChagwey](https://github.com/EslemChagwey)
