### Scalable Clinical Data Analytics: Predictive Glucose Response Modeling from Unstructured Patient Food Diaries

This project implements an end-to-end Data Analytics and Predictive Modeling pipeline designed to identify how specific food combinations impact blood glucose levels. By processing proprietary datasets from 30 participants, the system transforms unstructured "free-text" food diaries into a structured predictive model to forecast postprandial glucose spikes.

### Project Methodology & Pipeline

The core of this project is the transformation of "messy" clinical data into actionable biological insights. The process is divided into four professional stages:

1. Automated ETL & Data Standardization

* Source Ingestion: Processed raw data across 30 patient directories, handling multiple formats including .docx (Word), .xlsx (Excel), and .csv.
* Metadata Stripping: Automated removal of device-specific metadata headers (e.g., Clarity Dexcom exports) to reach the underlying time-series data.
* Schema Normalization: Standardized column naming conventions across all patient files to ensure a unified data structure for downstream processing.

2. Semantic Enrichment via Local LLM

* Unstructured Text Parsing: Utilized a Mistral-7B-Instruct-v0.2 model hosted locally on an NVIDIA A100 GPU to analyze free-text food entries.
* Nutritional Decomposition: Transformed vague entries (e.g., "Chicken Rice and Water") into structured components: Ingredients and Estimated Carbohydrate Counts.
* Feature Expansion: Generated high-dimensional semantic features that allow the model to understand the nutritional context of a meal beyond just the name.

3. Temporal Alignment & Bio-Metric Engineering

* Asynchronous Synchronization: Aligned discrete food diary timestamps with continuous glucose monitor (CGM) readings recorded at 5-minute intervals.
* Window Capture: Extracted a 120-minute postprandial window for every meal event to monitor the body's glycemic response.
* Metric Development (Danger Score): Engineered a custom metric to quantify spike severity:
    Danger Score = (Maximum Glucose Level during Spike) x (Duration of the Spike)

4. Predictive Modeling & Risk Classification

* Feature Embedding: Employed Sentence-BERT (all-MiniLM-L6-v2) to convert structured nutrition text into numerical vectors.
* Gradient Boosting: Trained an XGBoost Regressor to predict the Danger Score and Max Glucose based on the food consumed, physical activity, and baseline glucose levels.
* Risk Categorization: Classified results into RED (High Risk: >140mg/dL) and GREEN (Stable) categories to provide clear dietary guidance.

### Data Evolution: From Raw to Master

The data underwent a significant transformation to reach the final analytical state:

Data              Stage,Format.               Description
Raw Data          ".docx, .xlsx"    Messy, unformatted patient diaries and device-specific glucose exports."
Cleaned Data.         .csv.         Standardized files with unified column headers and metadata removed.
Enriched Data.        .csv. Dietary         logs updated with Mistral-7B nutritional breakdowns                                   (Ingredients/Carbs).
Final Master.    master_aligned_data.csv The Aligned Dataset: Every row represents a unique meal event                                        synced with its 120-minute biological response curve.


Gemini said
To make this look professional on GitHub, I have formatted the text using Markdown. When you paste this into your README.md file on GitHub, it will automatically render with bold headers, bullet points, and clean math equations.

Copy and paste the block below:

Scalable Clinical Data Analytics: Predictive Glucose Response Modeling from Unstructured Patient Food Diaries
This project implements an end-to-end Data Analytics and Predictive Modeling pipeline designed to identify how specific food combinations impact blood glucose levels. By processing proprietary datasets from 30 participants, the system transforms unstructured "free-text" food diaries into a structured predictive model to forecast postprandial glucose spikes.

### Project Methodology & Pipeline
The core of this project is the transformation of "messy" clinical data into actionable biological insights. The process is divided into four professional stages:

1. Automated ETL & Data Standardization
Source Ingestion: Processed raw data across 30 patient directories, handling multiple formats including .docx (Word), .xlsx (Excel), and .csv.

Metadata Stripping: Automated removal of device-specific metadata headers (e.g., Clarity Dexcom exports) to reach the underlying time-series data.

Schema Normalization: Standardized column naming conventions across all patient files to ensure a unified data structure for downstream processing.

2. Semantic Enrichment via Local LLM
Unstructured Text Parsing: Utilized a Mistral-7B-Instruct-v0.2 model hosted locally on an NVIDIA A100 GPU to analyze free-text food entries.

Nutritional Decomposition: Transformed vague entries (e.g., "Chicken Rice and Water") into structured components: Ingredients and Estimated Carbohydrate Counts.

Feature Expansion: Generated high-dimensional semantic features that allow the model to understand the nutritional context of a meal beyond just the name.

3. Temporal Alignment & Bio-Metric Engineering
Asynchronous Synchronization: Aligned discrete food diary timestamps with continuous glucose monitor (CGM) readings recorded at 5-minute intervals.

Window Capture: Extracted a 120-minute postprandial window for every meal event to monitor the body's glycemic response.

Metric Development (Danger Score): Engineered a custom metric to quantify spike severity:

Danger Score=(Maximum Glucose Level during Spike)×(Duration of the Spike)
4. Predictive Modeling & Risk Classification
Feature Embedding: Employed Sentence-BERT (all-MiniLM-L6-v2) to convert structured nutrition text into numerical vectors.

Gradient Boosting: Trained an XGBoost Regressor to predict the Danger Score and Max Glucose based on the food consumed, physical activity, and baseline glucose levels.

Risk Categorization: Classified results into RED (High Risk: >140 mg/dL) and GREEN (Stable) categories to provide clear dietary guidance.

### Data Evolution: From Raw to Master
The data underwent a significant transformation to reach the final analytical state:

Data Stage	Format	Description
Raw Data	.docx, .xlsx	Messy, unformatted patient diaries and device-specific glucose exports.
Cleaned Data	.csv	Standardized files with unified column headers and metadata removed.
Enriched Data	.csv	Dietary logs updated with Mistral-7B nutritional breakdowns (Ingredients/Carbs).
Final Master	master_aligned_data.csv	The Aligned Dataset: Every row represents a unique meal event synced with its 120-minute biological response curve.



### Technologies Used
* Language: Python 3.10+

* ML/NLP Models: Mistral-7B-Instruct, Sentence-Transformers (BERT), XGBoost.

* Data Libraries: Pandas, Numpy, Scikit-learn, Matplotlib, Seaborn.

* Hardware: NVIDIA A100 GPU (via Google Colab Pro).


