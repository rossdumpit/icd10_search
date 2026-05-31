# ICD-10 Offline Search App

A locally hosted search tool for ICD-10 external cause codes, built for trauma data classification work.

## Stack
- **Backend:** FastAPI (Python)
- **Database:** PostgreSQL
- **Frontend:** HTML/CSS/JavaScript

## Features
- Search across three ICD-10 tables: existing cause, activity engaged, and place of injury
- Smart search strategy: prefix match for code lookups (e.g. V00), fuzzy trigram search for descriptors, and substring match for short queries
- Select one code per category, displayed in slots at the top
- Fully offline, runs on localhost

## Setup
1. Create a postgres database called `traumaicd`
2. Enable the trigram extension: `CREATE EXTENSION pg_trgm;`
3. Import your ICD-10 CSV files into the three tables
4. Create a virtual environment and install dependencies: `pip install fastapi uvicorn psycopg2-binary`
5. Run the server: `uvicorn main:app --reload`
6. Open `localhost:8000` in your browser

## Tables
Each table has three columns: `code VARCHAR(10)`, `headings VARCHAR(50)`, `description TEXT`
