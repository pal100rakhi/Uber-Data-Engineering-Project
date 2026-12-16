# Uber Real Data Engineering Project

## Project Overview

This is an end-to-end data engineering project built using Microsoft Azure services and modern data engineering technologies.

In this project, GitHub is used as the source repository for Uber ride data. Azure Data Factory (ADF) is configured to connect to GitHub using an HTTP Linked Service and retrieve the source JSON files.

The ingested data is stored in Azure Data Lake Storage Gen2 and processed using Azure Databricks and PySpark, following the Medallion Architecture (Bronze, Silver, and Gold).

## Architecture and Data Flow

The project follows this workflow:

**GitHub → Azure Data Factory → Azure Data Lake Storage Gen2 → Azure Databricks → Bronze → Silver → Gold**

### 1. Source – GitHub
- Uber ride data and mapping JSON files are maintained in GitHub.
- GitHub acts as the source for the data ingestion process.
- Azure Data Factory accesses the source files through GitHub HTTP endpoints.

### 2. Data Ingestion – Azure Data Factory
- Configured an HTTP Linked Service to connect Azure Data Factory with GitHub.
- Created parameterized datasets to access multiple JSON files.
- Used pipeline activities such as ForEach and Copy Data to automate ingestion.
- Retrieved source files from GitHub and transferred them to Azure Data Lake Storage Gen2.

### 3. Raw Data Storage – Azure Data Lake Storage Gen2
- Stored ingested JSON files in the Raw layer.
- Organized source data for downstream processing.

### 4. Bronze Layer – Azure Databricks
- Loaded raw data into Databricks.
- Processed JSON source files using PySpark.
- Created Bronze Delta tables.

### 5. Silver Layer – Data Transformation
- Cleaned and transformed Bronze data.
- Applied PySpark and SQL transformations.
- Joined ride datasets with mapping tables.
- Prepared structured datasets for further analysis.

### 6. Gold Layer – Business-Level Data
- Worked on the final transformation layer.
- Prepared refined datasets for analytical and reporting purposes.

## Technologies Used

- Microsoft Azure Data Factory
- Azure Data Lake Storage Gen2
- Azure Databricks
- GitHub
- HTTP Linked Service
- PySpark
- Python
- SQL
- Delta Lake
- Apache Kafka (where applicable)

## Key Implementation Areas

- GitHub-to-Azure Data Factory integration.
- Automated JSON data ingestion using ADF pipelines.
- Parameterized datasets and dynamic file processing.
- Data storage in Azure Data Lake Storage Gen2.
- Medallion Architecture implementation.
- Data transformation using PySpark and SQL.
- Delta table creation and processing.

## Repository Structure

- `Code_Files/` – Databricks notebooks and Python/SQL scripts.
- `Data/` – Source JSON files.
- `templates/` – HTML templates.
- `api.py` – API application.
- `connection.py` – Connection-related code.
- `data.py` – Data-related application code.
- `requirements.txt` – Python dependencies.


## Learning and Implementation

This project was implemented as a hands-on learning project with the help of online tutorials and reference materials. I configured the Azure services, connected GitHub with Azure Data Factory, built ingestion workflows, and practiced data processing across the Bronze, Silver, and Gold layers.

