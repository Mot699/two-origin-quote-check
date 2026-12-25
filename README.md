# One batch, two warehouse origins

A five-parcel exercise for a shop reviewing a fulfilment contract. The parcel rows come back out of order. Pairing them by position puts a long-distance rate on a local shipment. Sorting by price can hide the same mistake.

## Try it offline

Save the three files together. Run `python3 pair.py` in that folder with Python 3.9 or later. The script reads local CSV files and prints the order alias, parcel alias, warehouse rate and own-account rate. It makes no network requests. You can also match the rows by parcel alias in a spreadsheet.

1. Find P01. The East warehouse quoted $6.00 against $5.40 on the shop account.
2. Change P01 in a copy of the rates file from East to West and run the check again. Expect a mismatch and no output rows. Restore East.
3. Total the two rate columns. They come to $43.00 and $37.50 for the same service. The shop pays an extra $1.25 to use its own carrier. Is that per order or per parcel?

Four orders bring the second total to $42.50. Five parcels bring it to $43.75. The answer changes because A11 shipped in two boxes. These figures are invented and exclude receiving, storage and pick fees.

## What to ask for before comparing rates

- Please quote the same origin, lane, service, billed weight and dispatch date on both accounts. State how dimensional weight, fuel and residential charges are handled.
- Mark missing prices as unavailable. Do not enter zero. State whether an order split between cartons triggers another fee.
- Show receiving for one full pallet and one mixed pallet separately. Specify storage units, minimum charges and which fees count toward the minimum.
- Provide an anonymised sample statement for the same volume range so we can reconcile the quote.

For your own run, work privately on copies. Use short ASCII aliases, positive whole billable ounces and positive USD amounts with two decimals. Keep both headers exactly as supplied. Run `python3 pair.py my-batch.csv my-rates.csv`. The script checks aliases, origin, lane, billed weight and price format. The service, dates and surcharge coverage still require a person to check them. Never post customer data, addresses, invoices, tracking codes or confidential rates. If you report an issue, use fictional rows.

## Optional worksheet

We make [Parcel Replay](https://sparkfarm.itch.io/parcel-replay), an offline US$5 worksheet for comparing the two totals and changing the fee basis. For this exercise you can paste the five output rows into its blank table. The example above works without a purchase. The separate free sample on the store uses different numbers.

Created with AI assistance. You may use, adapt and redistribute these practice files, including in commercial training. Provided without warranty.
