# ApexPlanet Data Analytics Internship – Task 5
## Automated Data Processing and Final Reporting

### Project Overview
This project focuses on automating the data analytics workflow using Python and presenting business insights through a Power BI dashboard.

The Superstore dataset was used to clean data, calculate key performance indicators (KPIs), and generate reports automatically.

### Tools and Technologies
- Python
- Pandas
- Excel
- Power BI
- Jupyter Notebook
- Windows Task Scheduler
- GitHub

### Project Structure
```text
ApexPlanet_Task5_Final_Submission/
│
├── automate_pipeline.py
├── run_automation.bat
├── requirements.txt
├── Superstore_KPI_Report.xlsx
├── ApexPlanet_Task5_Executive_Summary_Report.pdf
└── README.md
```

### Key Tasks Completed
1. Loaded the Superstore dataset using Python.
2. Removed duplicate records.
3. Handled missing values in important columns.
4. Exported the cleaned dataset.
5. Calculated key business KPIs:
   - Total Sales
   - Total Profit
   - Total Orders
6. Exported KPI results to Excel.
7. Created a Windows batch file to execute the automation script.
8. Configured Windows Task Scheduler to run the pipeline automatically.

### How to Run the Project

1. Install the required Python libraries:
   ```bash
   pip install -r requirements.txt
   ```
2. Place the source dataset in the same folder as the Python script.
3. Run the automation script:
   ```bash
   python automate_pipeline.py
   ```
4. The script generates:
   - `Superstore_Processed.csv`
   - `Superstore_KPI_Report.xlsx`

### Key Deliverables
- Python automation script
- Automated data processing pipeline
- Excel KPI report
- Executive summary PDF
- Scheduled automation using Windows Task Scheduler

### Author
** Kaviya M**

Data Analytics Intern  
ApexPlanet Software Pvt. Ltd.

