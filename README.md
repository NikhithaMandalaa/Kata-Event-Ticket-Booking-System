\# Event Ticket Booking System



A full-stack Event Ticket Booking System developed as part of the Incubyte Software Engineering Assessment. The application allows users to explore upcoming events, book tickets, view their bookings, and cancel reservations. Administrators can create, update, delete, and manage events.



\## Features



\### User Features

\- User registration and login.

\- JWT-based authentication.

\- Browse upcoming events.

\- Search and filter events by category.

\- Book multiple tickets.

\- View personal bookings.

\- Cancel bookings before the event starts.

\- Automatic seat availability updates after booking and cancellation.



\### Admin Features

\- Admin-only dashboard.

\- Create new events.

\- Update event details.

\- Delete events.

\- Add seats to existing events.

\- Manage event information and availability.



\## Technology Stack



\*\*Frontend\*\*

\- React.js

\- JavaScript

\- Tailwind CSS

\- Axios

\- React Router

\- Vite



\*\*Backend\*\*

\- Python

\- FastAPI

\- SQLAlchemy

\- Pydantic

\- JWT authentication

\- Argon2 password hashing



\*\*Database\*\*

\- PostgreSQL



\*\*Testing and Development\*\*

\- Pytest

\- HTTPX

\- Pytest Coverage

\- Alembic

\- Git and GitHub



\## Project Structure



```text

event-ticket-booking-system/

│

├── backend/

│   ├── app/

│   │   ├── api/

│   │   ├── core/

│   │   ├── models/

│   │   ├── schemas/

│   │   └── services/

│   ├── tests/

│   ├── alembic/

│   ├── alembic.ini

│   └── requirements.txt

│

├── frontend/

│   ├── public/

│   ├── src/

│   │   ├── assets/

│   │   ├── components/

│   │   ├── context/

│   │   ├── pages/

│   │   └── services/

│   ├── package.json

│   └── index.html

│

├── docs/

├── prompts/

├── screenshots/

├── .gitignore

└── README.md

```



\## Prerequisites



Install the following before running the project:



\- Python 3.10 or later

\- Node.js and npm

\- PostgreSQL

\- Git



\## Backend Setup



1\. Open a terminal and navigate to the backend:



```bash

cd backend

```



2\. Create a virtual environment:



```bash

python -m venv .venv

```



3\. Activate the virtual environment on Windows:



```powershell

.venv\\Scripts\\Activate.ps1

```



4\. Install dependencies:



```bash

pip install -r requirements.txt

```



5\. Create a PostgreSQL database and configure your environment variables in a `.env` file inside the backend folder:



```env

DATABASE\_URL=postgresql+psycopg://YOUR\_USER:YOUR\_PASSWORD@localhost:5432/event\_ticket\_db

SECRET\_KEY=YOUR\_SECRET\_KEY

ALGORITHM=HS256

ACCESS\_TOKEN\_EXPIRE\_MINUTES=30

```



Replace the placeholders with your own local configuration. Do not upload your actual `.env` file.



6\. Apply database migrations:



```bash

alembic upgrade head

```



7\. Start the backend:



```bash

uvicorn app.main:app --reload

```



Backend URL:



`http://127.0.0.1:8000`



API documentation:



`http://127.0.0.1:8000/docs`



\## Admin Account Setup



Public registration creates normal user accounts.



To assign administrator access, update the intended user's role directly in your PostgreSQL database:



```sql

UPDATE users

SET role = 'admin'

WHERE email = 'your-admin-email@example.com';

```



Use the email of an account you have already registered.



\## Frontend Setup



1\. Open another terminal.

2\. Navigate to the frontend:



```bash

cd frontend

```



3\. Install dependencies:



```bash

npm install

```



4\. Optionally create a `.env` file in the frontend folder:



```env

VITE\_API\_BASE\_URL=http://127.0.0.1:8000/api

```



5\. Start the development server:



```bash

npm run dev

```



Open the local URL displayed by Vite, usually:



`http://localhost:5173`



\## Running Tests



Run the tests from the backend folder with the virtual environment activated.



Configure the `DATABASE\_URL` environment variable to point to a separate test database named `event\_ticket\_test\_db` before running the tests.



For example, in Windows PowerShell:



```powershell

$env:DATABASE\_URL="YOUR\_TEST\_DATABASE\_CONNECTION\_STRING"

```



Run all tests:



```bash

python -m pytest -v

```



Run tests with coverage:



```bash

python -m pytest --cov=app --cov-report=term-missing

```



\### Test Results



\- Total tests passed: 33

\- Backend test coverage: 92%



These results reflect the local test run during development.



\## API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| POST | `/api/auth/register` | Register a user |

| POST | `/api/auth/login` | Login and receive JWT |

| GET | `/api/auth/me` | Get current user profile |

| POST | `/api/events` | Create an event (Admin) |

| GET | `/api/events` | List upcoming events |

| GET | `/api/events/search` | Search events |

| PUT | `/api/events/{id}` | Update an event (Admin) |

| DELETE | `/api/events/{id}` | Delete an event (Admin) |

| POST | `/api/events/{id}/add-seats` | Add event seats (Admin) |

| POST | `/api/events/{id}/book` | Book event tickets |

| GET | `/api/bookings/me` | View current user's bookings |

| POST | `/api/bookings/{id}/cancel` | Cancel a booking |



\## Screenshots

### Login Page
![Login Page](frontend/screenshots/Login.png.png)

### Registration Page
![Registration Page](frontend/screenshots/Register.png.png)

### User Events Dashboard
![User Events](frontend/screenshots/Users_Events1.png)

![User Events Categories](frontend/screenshots/Users_Events2.png)

### User My Bookings
![My Bookings](frontend/screenshots/User_MyBookings.png)

### Admin Dashboard
![Admin Dashboard](frontend/screenshots/Admin_Dashboard1.png)

![Admin Dashboard Events](frontend/screenshots/Admin_Dashboard2.png)

### Admin Event Management
![Admin Events](frontend/screenshots/Admin_Events1.png)

![Admin Event Management](frontend/screenshots/Admin_Events2.png)

### Admin My Bookings
![Admin My Bookings](frontend/screenshots/Admin_MyBookings.png)


\## My AI Usage

AI tools were used as development assistants during this project.



They helped with understanding the assessment requirements, planning the project structure, learning FastAPI and React concepts, debugging errors, reviewing implementation ideas, and preparing documentation.



I used the suggestions as guidance, reviewed the code, tested the application, and made changes while developing the project.



The backend functionality was verified using automated tests, with 33 tests passing and 92% test coverage in the reported local run.



AI assistance supported my learning and development process. I take responsibility for understanding the implementation and explaining the project.



Complete AI conversation histories are maintained separately in the `prompts/` directory as required by the assessment.



\## Future Improvements



\- Deploy the application to a cloud platform.

\- Add email notifications for bookings.

\- Improve automated frontend testing.

\- Add payment gateway integration.



\## Author



Developed as part of the Incubyte Software Engineering Assessment.
