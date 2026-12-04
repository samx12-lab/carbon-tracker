# Carbon Tracker

A Django web application for estimating carbon emissions from individual monthly consumption.

## Existing project features

- User registration and login using Django authentication
- Individual monthly carbon estimate from electricity, petrol, LPG, and waste inputs
- Yearly estimate calculated from the monthly estimate
- Status indicator against the project's configured yearly threshold
- Original green-themed HTML/CSS interface

## Technology

- Python
- Django
- SQLite by default (MySQL can be configured)
- pandas
- scikit-learn

## Run locally (macOS)

1. Open Terminal and move into this project directory:

   ```bash
   cd "CarbonTracker_repaired"
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Create the local database tables:

   ```bash
   python manage.py migrate
   ```

5. Start the development server:

   ```bash
   python manage.py runserver
   ```

6. Open http://127.0.0.1:8000/ and create an account.

## Notes about the existing calculation

The original project uses these factors:

- Electricity: 0.7
- Petrol: 2.31
- LPG: 3.0
- Waste: 0.5

The Decision Tree is trained from a small synthetic dataset generated in `tracker/views.py`. It is retained to preserve the original project logic, but its predictions should be treated as a demonstration rather than a scientifically validated emissions model. The yearly value is the monthly estimate multiplied by 12, and the project threshold is 2,000 kg CO2e/year.

These factors and thresholds are preserved from the uploaded source; validate them against authoritative regional emissions-factor sources before using the calculator for real-world reporting.

## Database configuration

SQLite is used by default, so no MySQL server or password is required for local setup.

For MySQL, install `mysqlclient`, set `DB_ENGINE=mysql`, and configure the `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` environment variables. Never commit real credentials or `.env` files.

## Current scope

The original Industry calculator card is retained in the home page and marked "Coming Soon" because no industry-calculation implementation was present in the uploaded source.
