# Water Quality Prediction API

A Machine Learning based API that predicts whether water is safe or contaminated based on chemical composition. The system analyzes multiple water quality parameters and uses a trained RandomForest model to determine safety.

This project demonstrates how machine learning models can be integrated with a production-style backend using FastAPI, SQLAlchemy, and SQLite.



## Problem Statement

Water contamination is a major global issue affecting public health, environmental safety, and industrial processes. Determining whether water is safe requires analyzing several chemical parameters such as aluminium, ammonia, arsenic, barium, cadmium, chloramine, chromium, copper, and others.

Manual analysis and interpretation of these values can be time-consuming and may require expert knowledge.

This project uses a machine learning model trained on water quality data to automatically predict whether water is safe or unsafe based on these chemical measurements.



## Who This Project Helps

This system is designed primarily for organizations and platforms that monitor or manage water quality. Instead of being used directly by individuals, it can be integrated into larger monitoring systems.

Potential users include:
	-	Water treatment companies monitoring drinking water safety
	-	Industrial facilities testing water before usage or discharge
	-	Environmental monitoring platforms analyzing contamination levels
	-	Government water quality monitoring systems
	-	Researchers studying water contamination patterns
	-	Developers learning how to deploy machine learning models using FastAPI



## Features
- Machine Learning based water safety prediction
- FastAPI REST API backend
- SQLAlchemy database integration
- Prediction data stored in SQLite database
- Simple frontend interface for testing predictions
- Automatic API documentation with Swagger



## Tech Stack

Backend
- FastAPI
- Python

Machine Learning
- Scikit-learn
- Pandas
- NumPy

Database
- SQLite
- SQLAlchemy

Frontend
- HTML
- CSS

## Frontend Note

The frontend included in this project is a minimal HTML/CSS interface used only for testing the API.

The primary focus of this project is the backend architecture, including the FastAPI service, machine learning model integration, and database storage. The frontend was generated with the assistance of AI tools to provide a simple interface for sending requests to the API.

## Project Structure

```
water-quality-system
│
├── app
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schema.py
│
├── model
│   ├── water_model.py
│   └── water_quality.pkl
│
├── data
│   └── waterQuality1.csv
│
├── frontend
│   ├── index.html
│   └── water.jpeg
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

Clone the repository

```bash
git clone https://github.com/Ashib-Nazer/water-quality-system.git
cd water-quality-system
```

Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

## Run the API
```bash
uvicorn app.main:app --reload
```

## API Documentation
```
http://127.0.0.1:8000/docs
```