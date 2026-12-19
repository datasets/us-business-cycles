US recessions have become shorter and expansions longer. Since 1945 the average recession has lasted 10 months and the average expansion 64; before 1919 they averaged 22 and 27 months. This dataset gives every US business cycle peak and trough dated by the National Bureau of Economic Research's Business Cycle Dating Committee, the accepted arbiter of American recessions, from the trough of December 1854 to the trough of April 2020: 34 recessions in all.

## What stands out

- **The longest expansion ran 128 months**, from June 2009 to February 2020; it was followed by the shortest recession on record, two months in the spring of 2020.
- **The longest recession lasted 65 months**, from October 1873 to March 1879. The Great Depression's first downturn ran 43 months, from August 1929 to March 1933.
- **Five of the six longest expansions came after 1960** (the exception is 1938-45, the war boom).

## Data

- `data/business-cycles.csv`: one row per cycle: the month and quarter of the peak and trough, the length of the recession (peak to trough), of the expansion before it (previous trough to peak), and of the whole cycle measured trough to trough and peak to peak, in months. The first row is the trough of December 1854, where the chronology starts.

A recession, for the NBER, is a significant decline in economic activity spread across the economy and usually lasting more than a few months (a very deep, widespread fall, like that of 2020, can count even if brief); a recession starts the month after the peak and ends at the trough; the committee dates peaks and troughs months or years after the fact, looking at employment, income, output and spending. It dates monthly and quarterly turning points separately, so the quarter can differ from the month's quarter (the 2020 peak was February 2020 but the fourth quarter of 2019). Averages above are NBER's own, for the periods it publishes.

## Source and licence

National Bureau of Economic Research, [US Business Cycle Expansions and Contractions](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions), from the committee's [chronology spreadsheet](https://www.nber.org/sites/default/files/2023-03/BCDC_spreadsheet_for_website.xlsx) (kept in `archive/`). Dates of turning points are facts and not subject to copyright; please cite the NBER Business Cycle Dating Committee.

## Upkeep

Frozen snapshot, built on 19 December 2026; the latest turning point is the trough of April 2020. The committee announces new peaks and troughs only occasionally; when it does, adding one means saving its new spreadsheet in `archive/` and running `python3 scripts/build.py` (it needs openpyxl).
