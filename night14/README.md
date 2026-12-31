# Night 14: Excel governance report with pandas

Reads a sample Power Platform inventory, joins it to owner details and exports a four-sheet workbook.

![Excel report](sample/report.png)

| Sheet | Shows |
|---|---|
| Summary | Items and longest unused per environment |
| Inventory | Every app and flow, with owner department and status |
| Cleanup | PROD items that are stale and either have no owner or are off |
| Leavers | Items owned by people who have left |

[Download the sample workbook](sample/governance_report_sample.xlsx) · All data is fictional.

**Run it:** `python night14/report.py`