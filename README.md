# Smart Recruitment & Offer Letter Verification System

A modern, 3D interactive web application for detecting fake internship and job offers. Built with Django, MySQL, Three.js, and CSS3.

## Features

- **3D Interactive UI:** Landing page with floating particles and 3D objects.
- **Offer Letter Generator:** Create professional offer letters (PDF-style).
- **Fake Offer Detection:** AI-based keyword analysis and risk meter.
- **Fraud Reporting:** Report suspicious companies and offers.
- **Dashboard:** Visualize statistics on verified vs. fake offers.
- **Verification System:** Verify offer authenticity using a unique ID.

## Tech Stack

- **Frontend:** HTML5, CSS3, JavaScript, Three.js
- **Backend:** Python Django
- **Database:** MySQL

## Installation

1. **Clone the repository:**

   ```bash
   git clone <repository_url>
   cd smart_recruit
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Database:**
   - Ensure MySQL is running.
   - Create the database using the provided SQL script or manually:
     ```sql
     CREATE DATABASE smart_recruit_db;
     ```
   - Update `DATABASES` in `smart_recruit/settings.py` with your MySQL credentials.

4. **Run Migrations:**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Run the Server:**

   ```bash
   python manage.py runserver
   ```

6. **Access the App:**
   Open `http://127.0.0.1:8000/` in your browser.

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License

[MIT](https://choosealicense.com/licenses/mit/)
