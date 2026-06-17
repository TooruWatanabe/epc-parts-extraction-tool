# EPC Parts Extraction Automation Tool

![Before After Workflow](docs/before_after_workflow.png)

## Business Impact

✅ Reduced processing time from **21 minutes to 5 minutes** for 40 maintenance part numbers

✅ Achieved **76% reduction** in manual processing effort

✅ Improved throughput by **4.2×**

✅ Saved **16 minutes per request**

✅ Eliminated repetitive manual copy-and-paste operations

✅ Distributed as a standalone Windows EXE for non-technical users

---

## Overview

This project automates part number extraction from a web-based Electronic Parts Catalog (EPC).

Traditionally, users had to manually search vehicle VINs, search FIG numbers, identify matching part numbers, and copy results into Excel. This repetitive workflow was automated using Python and distributed as a Windows executable for business users.

---

## Business Problem

Maintenance parts lists are often created using combinations of:

* VIN (Vehicle Identification Number)
* FIG Number (Parts Diagram Number)

For each VIN / FIG combination, users were required to:

1. Log into the EPC system
2. Search VIN
3. Search FIG
4. Locate the correct part number
5. Copy the result
6. Paste into Excel

The process had to be repeated for every part number.

For a typical maintenance parts list containing 40 part numbers, the process required approximately **21 minutes** of repetitive manual work.

---

## Solution

Developed a Python-based automation tool that:

* Reads VIN and FIG combinations from a CSV file
* Automatically logs into the EPC system
* Performs VIN and FIG searches
* Extracts matching part numbers
* Updates the CSV file with extracted part numbers
* Generates a completed output CSV
* Runs as a standalone Windows EXE

The tool enables business users to perform batch processing without requiring a Python environment.

---

## Workflow

### Input CSV

```csv
VIN,FIG,PART_NO,PART_NAME
JP24FXH7L00066,1130-06,,Air Cleaner Element
JP24FXH7L00066,1013-03,,Engine Oil
JP24FXH7L00066,1050-02,,Engine Oil Filter
JP24FXH7L00066,1041-02,,Fuel Filter
JP24FXH7L00066,1041-57,,Fuel Filter
```

↓

### Python Automation

* Automatic Login
* VIN Search
* FIG Search
* Part Number Extraction
* CSV Update

↓

### Output CSV

```csv
VIN,FIG,PART_NO,PART_NAME
JP24FXH7L00066,1130-06,78-97062-294,Air Cleaner Element
JP24FXH7L00066,1013-03,78-97062-294,Engine Oil
JP24FXH7L00066,1050-02,78-97329-911,Engine Oil Filter
JP24FXH7L00066,1041-02,78-94144-613,Fuel Filter
JP24FXH7L00066,1041-57,89-09571-414,Fuel Filter
```

---

## Technologies Used

* Python
* Playwright
* Pandas
* CSV Processing
* PyInstaller
* Microsoft Edge WebDriver

---

## Results

| Metric                  | Before   | After      |
| ----------------------- | -------- | ---------- |
| Processing Time         | 21 min   | 5 min      |
| Part Numbers Processed  | 40       | 40         |
| Copy & Paste Operations | Required | Eliminated |
| Execution Method        | Manual   | Automated  |

### Performance Improvement

* Time saved per request: **16 minutes**
* Processing time reduction: **76%**
* Throughput improvement: **4.2×**

---

## Repository Structure

```text
epc-parts-extraction-tool/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   └── epc_csv.py
│
├── docs/
│   ├── workflow_comparison.html
│   └── before_after_workflow.png
│
├── sample_data/
│   ├── parts_list.csv
│   └── parts_list_result_sample.csv
│
└── screenshots/
    ├── input_csv.png
    └── output_csv.png
```

---

## Future Enhancements

* Multi-VIN batch processing
* Logging and error reporting
* Configuration file support
* Docker deployment
* Scheduled execution

---

## Note

Production URLs, credentials, and customer information have been anonymized to protect company information.

Part numbers shown in this repository are sample values used for demonstration purposes only.

