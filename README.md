# Place Review REST API

This project implements a REST API for users to review places (shops, restaurants, doctors, etc.)


## Assumptions
- Authentication is out of scope; all APIs assume an authenticated user and accept `user_id` from the client.
- A user can leave only one review per place; submitting another review updates the existing one.
- Places are uniquely identified by name and address.
- Review association prioritizes place name matching to align with task requirements.

## Setup Instructions

1. Install dependencies:
   pip install -r requirements.txt


2. Run database migrations:
   python manage.py migrate

3. Start the development server:
   python manage.py runserver
  
## Data Population
A `populate_data.py` script is included to generate sample users, places, and reviews.
Run it via Django shell:
python manage.py shell
Then paste the script contents and execute.


