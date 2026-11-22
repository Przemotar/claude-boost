# csvtidy

Clean messy CSV files from the command line.

```
csvtidy input.csv -o clean.csv          # trim cells, drop empty rows
csvtidy input.csv --dedupe              # drop duplicate rows
csvtidy input.csv --json > out.json     # convert to JSON
csvtidy input.csv --encoding cp1252     # read legacy encodings
```

Tested on Windows, macOS and Linux.
