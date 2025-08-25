#!/bin/bash

URL="https://www.amfiindia.com/spages/NAVAll.txt"
OUTPUT_FILE="amfi_nav_data.tsv"

curl -sS "$URL" | awk -F';' '
    BEGIN { OFS="\t" }
    $4 ~ /^[0-9.]*$/ {
        print $2, $5
    }
' > "$OUTPUT_FILE"

echo "Data has been successfully extracted and saved to $OUTPUT_FILE"