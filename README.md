# Team Availability Tracker

A simple web application to manage and monitor team members' availability.

## Features
- Display team members and their roles.
- Show available and unavailable status.
- Update availability using buttons.
- Display total and available member counts.
- Store member details using SQLite.
- Responsive design for desktop and mobile.

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## How to Run

1. Install the required packages:

   `py -m pip install -r requirements.txt`

2. Start the application:

   `py app.py`

3. Open your browser:

   `http://127.0.0.1:5000/`

## API Endpoints

- `GET /members` – View all team members.
- `PATCH /members/<id>` – Update a member's availability.

## Screenshots

### Desktop View
![Desktop Screenshot](desktop-screenshot.png)

### Mobile View
![Mobile Screenshot](mobile-screenshot.png)