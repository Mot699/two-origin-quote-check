"""Pair synthetic or anonymised parcel rates. Local standard-library Python only."""
import csv
import re
import sys
from pathlib import Path


def load(path, header):
    rows = {}
    with Path(path).open(encoding='utf-8-sig', newline='') as handle:
        data = csv.DictReader(handle)
        if data.fieldnames != header.split(','):
            raise ValueError('Check column names and order in ' + str(path))
        for row in data:
            if None in row or None in row.values():
                raise ValueError('Unexpected column count')
            if not all(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,19}', row[key])
                       for key in ('order','parcel','origin','lane') if key in row):
                raise ValueError('Use plain aliases only')
            if not re.fullmatch(r'[1-9][0-9]{0,5}', row['weight_oz']):
                raise ValueError('Use positive integer billable ounces')
            if row['parcel'] in rows:
                raise ValueError('Duplicate parcel alias')
            rows[row['parcel']] = row
    if not rows:
        raise ValueError('An input has no parcels')
    return rows


def pair(batch, rates):
    parcels = load(batch, 'order,parcel,origin,lane,weight_oz')
    quotes = load(rates, 'parcel,origin,lane,weight_oz,warehouse_usd,own_usd')
    if parcels.keys() != quotes.keys():
        raise ValueError('The two files must describe exactly the same parcels')
    lines = []
    for key, row in parcels.items():
        quote = quotes[key]
        if any(row[k] != quote[k] for k in ('origin','lane','weight_oz')):
            raise ValueError('Origin, lane or billable weight differs for ' + key)
        amounts = [quote[k] for k in ('warehouse_usd','own_usd')]
        if any(not re.fullmatch(r'[0-9]{1,6}\.[0-9]{2}', x) or int(x.replace('.','')) == 0 for x in amounts):
            raise ValueError('Both USD rates must be positive with two decimals')
        lines.append(','.join([row['order'],key,*amounts]))
    return lines


if __name__ == '__main__':
    try:
        if len(sys.argv) not in (1,3):
            raise ValueError('Pass the batch and the paired rates together')
        print(*pair(*(sys.argv[1:] or ['batch.csv','rates.csv'])),sep='\n')
    except (ValueError, OSError, csv.Error) as exc:
        sys.exit(str(exc))
