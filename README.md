# Crop Health Analyzer – Image-Based Farming Solution

Crop Health Analyzer is a desktop-based Python application developed as a micro project in the agriculture domain. It helps users analyze crop images using image processing techniques and stores the analysis results in a MySQL database.

The application is built using **Python, Tkinter, MySQL, Pillow, and OpenCV** and is designed to satisfy academic rubric requirements while also following a cleaner industry-style architecture.

## Features

- Multi-page Tkinter desktop application
- Secure login screen
- Dashboard with analytics
- Crop image upload and processing
- Health score calculation
- Disease / stress classification
- Smart crop advice generation
- MySQL database integration
- Full CRUD for crop and farmer records
- Analysis history with saved results
- CSV / PDF export support
- Form validations and error handling

## Tech Stack

- Python 3.10
- Tkinter
- MySQL
- OpenCV
- Pillow

## Project Structure

```text
crop_health_analyzer_pro/
│
├── main.py
├── requirements.txt
├── README.md
├── schema.sql
│
├── config/
├── core/
├── database/
├── services/
├── gui/
├── exports/
└── assets/