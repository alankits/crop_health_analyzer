# Crop Health Analyzer – Image-Based Farming Solution

A professional Tkinter + MySQL micro project for image-based crop health analysis.

## Highlights
- Modern multi-page Tkinter UI with sidebar navigation
- MySQL database integration
- Full CRUD for crops, farmers, and analysis history
- Image processing using OpenCV + Pillow
- Health score, health classification, and smart agronomy advice
- Dashboard analytics with charts and recent uploads
- CSV and PDF export of analysis history
- Validation, status messages, and error handling

## Default Login
- Username: `admin`
- Password: `admin123`

> Password is stored as a SHA-256 hash in the schema for a better academic demo.

## Setup
1. Create a MySQL database using `schema.sql`
2. Update connection values in `config/settings.py` or set environment variables
3. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   python main.py
   ```
