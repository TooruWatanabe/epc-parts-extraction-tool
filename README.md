# EPC Parts Extraction Automation Tool

## Overview

This project automates part number extraction from a web-based Electronic Parts Catalog (EPC).

Traditionally, users had to manually:

* Search vehicle VINs
* Search FIG numbers
* Identify matching part numbers
* Copy and paste results into Excel

This repetitive workflow was automated using Python and distributed as a Windows executable for non-technical users.

---

## Business Problem

Maintenance parts lists are often created using combinations of:

* VIN (Vehicle Identification Number)
* FIG Number (Parts Diagram Number)

For each VIN/FIG combination, users were required to:

1. Log into the EPC system
2. Search VIN
3. Search FIG
4. Locate the correct part number
5. Copy the result
6. Paste into Excel

The process had to be repeated for every part number.

---

## Solution

Developed a Python-based automation tool that:

* Reads VIN and FIG combinations from a CSV file
* Automatically logs into the EPC system
* Performs VIN and FIG searches
* Extracts matching part numbers
* Writes results back to a CSV file
* Runs as a standalone Windows EXE

---

## Workflow

Input CSV

```text
VIN,FIG
VIN001,041-002
VIN001,041-040
VIN002,041-002
...
```

↓

Python Automation

* Login
* VIN Search
* FIG Search
* Part Number Extraction

↓

Output CSV

```text
VIN,FIG,Part Number
VIN001,041-002,8-94144-613-0
VIN001,041-040,8-98017-562-0
...
```

---

## Technologies Used

* Python
* Selenium
* Pandas
* CSV Processing
* PyInstaller
* Microsoft Edge WebDriver

---

## Results

### Before

* Manual VIN search
* Manual FIG search
* Manual copy & paste
* 21 minutes required for 40 part numbers

### After

* CSV-driven batch processing
* Automated part number extraction
* Automatic CSV generation
* 5 minutes required for 40 part numbers

### Impact

* Reduced processing time from 21 minutes to 5 minutes
* Saved 16 minutes per request
* Reduced manual effort by 76%
* Improved throughput by 4.2×
* Eliminated repetitive copy-and-paste operations
* Distributed as a Windows EXE for business users

---

## Note

The actual production system, URLs, credentials, VINs, and part numbers have been anonymized to protect company information.
