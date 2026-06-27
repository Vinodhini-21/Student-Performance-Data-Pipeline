# Building a Data Pipeline using Python

## Project Overview

This project demonstrates a simple data pipeline using Python and Pandas to process a student performance dataset. The pipeline reads the input dataset, cleans the data, performs basic transformations, and saves the processed data as a new CSV file.

## Objectives

- Load the student performance dataset.
- Remove duplicate and missing records.
- Calculate the average score of each student.
- Assign grades based on the average score.
- Save the processed dataset for further analysis.

## Technologies Used

- Python 3.x
- Pandas

## Project Structure

```
Building-Data-Pipeline/
│
├── data/
│   ├── StudentsPerformance.csv
│   └── cleaned_students.csv
│
├── pipeline.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Data Pipeline Workflow

```
Input Dataset
      │
      ▼
Load CSV using Pandas
      │
      ▼
Remove Duplicates
      │
      ▼
Remove Missing Values
      │
      ▼
Calculate Average Score
      │
      ▼
Assign Grade
      │
      ▼
Save Cleaned Dataset
```

## Input Dataset

The dataset contains information about student performance, including:

- Gender
- Race/Ethnicity
- Parental Level of Education
- Lunch Type
- Test Preparation Course
- Math Score
- Reading Score
- Writing Score

## Output Dataset

The processed dataset includes all original columns along with:

- **Average Score**
- **Grade**

## Grade Criteria

| Average Score | Grade |
|--------------:|:-----:|
| 90 - 100 | A |
| 80 - 89 | B |
| 70 - 79 | C |
| 60 - 69 | D |
| Below 60 | F |

## How to Run

### Install the required library

```bash
pip install -r requirements.txt
```

### Run the pipeline

```bash
python pipeline.py
```

## Output

After successful execution, the cleaned dataset is generated at:

```
data/cleaned_students.csv
```

## Author

Vinodhini
