Loggers, fishers and roofers are the most likely Americans to be killed at work. In 2024 roofers died at 15 times the rate of all workers, and their rate has risen by about half since the late 2000s. Deaths per 100,000 full-time equivalent workers, by occupation, every year from 2006 to 2024, from the Bureau of Labor Statistics' Census of Fatal Occupational Injuries (CFOI).

This is a frozen snapshot of the BLS tables as retrieved on 13 December 2026. The 2024 figures, released in February 2026, are the latest.

## What stands out

In 2024, 110 of every 100,000 full-time loggers were killed at work, along with 89 fishers and hunters and 49 roofers. The rate for all workers was 3.3. Firefighters, at 4.0, were close to the average.

Roofing has become more dangerous. Roofers' fatal injury rate averaged 34 per 100,000 in 2006–2010 and 53 in 2020–2024, a rise of about half, while the rate for all workers fell slightly, from 3.8 to 3.5.

## Data

### data/fatal-injury-rates-by-occupation.csv

One row per occupation and year (1,373 rows; 60 to 79 occupations and groups a year, plus all workers).

- `year`: calendar year of the deaths.
- `occupation`: occupation or occupation group, named as BLS named it that year. "All workers" is the table's total row.
- `soc_code`: Standard Occupational Classification code(s), as BLS gives them. Published from 2017 only.
- `soc_version`: the SOC edition that year: 2000 (2006–2010), 2010 (2011–2018) or 2018 (2019 on).
- `level`: place in BLS's hierarchy, from the table's indentation: 0 all workers, 1 broad groups (such as service occupations), 2 major groups (such as protective service), 3 and 4 detailed occupations (such as firefighters).
- `fatal_injuries`: number of deaths. In these tables to 2018 only.
- `hours_worked_millions`: total hours worked in the occupation, in millions, from the Current Population Survey. Rounded to the nearest 100 million from 2019.
- `fatal_injury_rate`: deaths per 100,000 full-time equivalent workers, where a full-time worker works 2,000 hours a year. BLS calculates it as deaths ÷ hours worked × 200,000,000.
- `margin_of_error`: BLS's margin of error on the rate, from sampling error in the survey hours. Published from 2016.

Values are as published. The 2018 table stores unrounded figures; they are rounded here to the precision BLS displays (rate to one decimal place, hours to whole millions, margin of error to two decimals).

## How to read it

- **Only selected occupations.** Each year BLS lists the major groups and the detailed occupations with enough deaths and hours to publish a rate, so some appear only in some years. Firefighters, for example, appear in 2017, 2018 and 2024.
- **Small occupations swing.** Logging and fishing employ about 100 million hours a year each (50,000 full-time workers), so a handful of deaths moves the rate a lot. Use the margin of error, or average over several years, before reading much into one year.
- **Occupation definitions change** with each SOC edition, in 2011 and 2019. Roofers (47-2181) are defined the same way throughout; for groups, check `soc_version` before comparing across those years.
- **Who is counted.** Civilian workers aged 16 and over, employees and self-employed. Hours come from the CPS, which excludes the military and volunteers; deaths in those groups are left out of the rates.
- Rates for 2006 and 2007 were computed on the hours basis after BLS moved to it with 2008 data; BLS corrected some 2006–2015 rates in 2016, and these files contain the corrected figures.

## Source and licence

US Bureau of Labor Statistics, Census of Fatal Occupational Injuries, "Fatal occupational injuries, total hours worked, and rates of fatal occupational injuries by selected worker characteristics, occupations, and industries, civilian workers", one table per year:

- 2023 and 2024: https://www.bls.gov/iif/fatal-injuries-tables.htm
- 2006–2022: https://www.bls.gov/iif/fatal-injuries-tables/archive.htm
- Method: https://www.bls.gov/iif/additional-resources/cfoi-hours-based-rates.htm

BLS data are works of the US federal government and in the public domain (https://www.bls.gov/opub/copyright-information.htm). Please credit: US Bureau of Labor Statistics, Census of Fatal Occupational Injuries. The 19 original spreadsheets, their checksums and the build script are in the repository (`archive/`, `scripts/build.py`).

## Upkeep

Frozen snapshot, retrieved 13 December 2026. BLS publishes each year's rates about 12 to 14 months later; the 2025 table is not yet out. To add a year, save its table as `archive/rates-<year>.xlsx`, extend the year range in `scripts/build.py` and run `python3 scripts/build.py`.
