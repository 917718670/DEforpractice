
# Azure Data Engineering Project

## Project Overview
This project demonstrates an end-to-end Data Engineering pipeline using Azure Data Factory, Azure Data Lake Storage, Databricks and PySpark.

The main objective is to extract data from different sources, transform the data and load it into the destination.

## Technologies Used
- Python
- SQL
- PySpark
- Azure Data Factory (ADF)
- Azure Data Lake Storage (ADLS)
- Azure Databricks
- Git & GitHub

## Project Architecture

1. Extract data from the source system.
2. Use Azure Data Factory to orchestrate the pipeline.
3. Store raw data in Azure Data Lake Storage.
4. Use Databricks and PySpark for data transformation.
5. Perform data cleansing and validation.
6. Load transformed data into the target destination.

## Project Structure

```text
Azure-Data-Engineering/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── data_ingestion.py
│   ├── data_transformation.py
│   └── data_validation.py
│
├── sql/
│   └── transformation.sql
│
├── pipelines/
│   └── pipeline_details.md
│
├── README.md
└── requirements.txt
```

## Key Features
- Data ingestion from source systems.
- Data transformation using PySpark.
- Data cleansing and handling missing values.
- Pipeline orchestration using ADF.
- Data storage using Azure Data Lake.
- Data validation and quality checks.

## How to Run

1. Clone the repository.
2. Install the required dependencies.
3. Configure Azure credentials.
4. Open the Databricks notebook.
5. Execute the notebook cells.

## Learning Outcomes
- Understanding ETL and ELT processes.
- Working with Azure Data Factory.
- Performing transformations using PySpark.
- Understanding Data Lake architecture.
- Building end-to-end data pipelines.

## Author
Your Name
