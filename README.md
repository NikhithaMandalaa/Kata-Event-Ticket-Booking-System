*Event Ticket Booking System*

*About the Project*

I developed this Event Ticket Booking System as part of the Incubyte Software Engineering Assessment. The main idea behind this project is to make event discovery and ticket booking simple for users while providing administrators with an easy way to manage events.

Users can register, log in, explore upcoming events, search for events, book tickets, and manage their reservations. Administrators have additional access to create events, update event details, manage available seats, and delete events.

While developing this application, I focused on understanding how a frontend, backend, and database work together in a real-world application. I also worked on authentication, API development, database relationships, booking validations, and automated testing.

*What Can You Do With This Application?*

*For Users*

- Create an account and securely log in.
- Browse upcoming events.
- Search for events and filter them by category.
- View event information, including venue, date, time, ticket price, and available seats.
- Book one or multiple tickets, depending on seat availability.
- View personal booking details in the My Bookings section.
- Cancel bookings before the event starts.
- See seat availability updated automatically after booking or cancellation.

*For Administrators*

- Access a separate admin dashboard.
- Create new events with unique event codes.
- Update existing event information.
- Delete events.
- Add additional seats to existing events.
- Manage event categories, dates, prices, venues, and seat availability.

*How the Booking Process Works*

I implemented booking validations to make sure that ticket reservations are handled correctly.

Some of the important rules followed in the application are:

- Each event has a unique event code.
- Users must select at least one ticket.
- A booking cannot exceed the number of available seats.
- Users cannot book events that have already started.
- If a booking fails, the available seat count should remain unchanged.
- The total booking price is calculated using the ticket price and selected ticket quantity.
- Booking information, including the booking date, ticket quantity, total price, and booking status, is stored in the database.
- Only the user who made a booking can cancel it.
- A booking cannot be cancelled more than once.
- Cancellation is allowed only before the event starts.
- When a booking is cancelled successfully, the corresponding seats become available again.

These validations help maintain consistency between bookings and event seat availability.

*Technologies I Used*

I selected the following technologies to build the application:

**Frontend**
- React.js
- JavaScript
- Tailwind CSS
- Axios
- React Router
- Vite

**Backend**
- Python
- FastAPI
- SQLAlchemy
- Pydantic
- JWT authentication
- Argon2 password hashing

**Database**
- PostgreSQL

**Testing and Development Tools**
- Pytest
- HTTPX
- Pytest Coverage
- Alembic
- Git
- GitHub

*Project Structure*

The project is organised into separate frontend and backend folders to keep the application manageable.

```text
Kata-Event-Ticket-Booking-System/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── services/
│   │
│   ├── tests/
│   ├── alembic/
│   ├── alembic.ini
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── context/
│   │   ├── pages/
│   │   └── services/
│   │
│   ├── screenshots/
│   ├── package.json
│   ├── package-lock.json
│   └── .env.example
│
├── prompts/
│   └── conversation-links.txt
│
├── .gitignore
└── README.md
```

Getting Started

If you would like to run this project on your local machine, follow the instructions below.

*Prerequisites*

Make sure you have installed:

- Python 3.10 or later
- Node.js and npm
- PostgreSQL
- Git

* 1. Clone the Repository

```bash
git clone https://github.com/NikhithaMandalaa/Kata-Event-Ticket-Booking-System.git
cd Kata-Event-Ticket-Booking-System
```

* 2. Backend Setup

Open a terminal and navigate to the backend folder.

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

* 3. Database Configuration

Make sure PostgreSQL is running and create a database named `event_ticket_db`.

Create a `.env` file inside the backend folder using `.env.example` as a reference.

Configure the following values:

```env
DATABASE_URL=postgresql://ticket_user:YOUR_PASSWORD@localhost:5432/event_ticket_db
SECRET_KEY=YOUR_SECRET_KEY
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Replace the example username, password, and secret key with your own local configuration.

Keep your actual `.env` file private. Never upload database passwords or secret keys to GitHub.

* 4. Apply Database Migrations

From the backend folder, run:

```bash
alembic upgrade head
```

This creates the database tables using the migration files included in the project.

* 5. Start the Backend Server

```bash
uvicorn app.main:app --reload
```

The backend runs at:

http://127.0.0.1:8000

You can explore and test the API using FastAPI's interactive documentation:

http://127.0.0.1:8000/docs

* 6. Admin Account Setup

New registrations create normal user accounts.

To give an existing registered account administrator access, update its role in PostgreSQL:

```sql
UPDATE users
SET role = 'admin'
WHERE email = 'your-admin-email@example.com';
```

Replace the email with the email address of the account you registered.

* 7. Frontend Setup

Open a second terminal and navigate to the frontend folder:

```bash
cd frontend
```

Install the frontend dependencies:

```bash
npm install
```

Create a `.env` file using the provided `.env.example` file.

The frontend API configuration should be:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api
```

Start the frontend development server:

```bash
npm run dev
```

Open the local URL displayed in the terminal. It is usually:

http://localhost:5173

Keep both the backend and frontend servers running while using the application.

*Running the Tests*

Testing was an important part of developing this project. I used Pytest and HTTPX to test the backend API functionality and verify different application scenarios.

The test suite uses a separate PostgreSQL database named `event_ticket_test_db` to avoid affecting the development database.

From the backend folder, activate the virtual environment and run:

```bash
python -m pytest -v
```

To generate a test coverage report:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

 *Test Results*

During my local development and testing:

- Total tests passed: **33**
- Backend test coverage: **92%**

These results represent the test run completed during development.

*API Endpoints*

The following endpoints are implemented in the backend.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/auth/register` | Register a new user |
| POST | `/api/auth/login` | Authenticate and receive a JWT |
| GET | `/api/auth/me` | Get the current user's profile |
| POST | `/api/events` | Create an event (Admin) |
| GET | `/api/events` | Retrieve upcoming events |
| GET | `/api/events/search` | Search events |
| PUT | `/api/events/{id}` | Update an event (Admin) |
| DELETE | `/api/events/{id}` | Delete an event (Admin) |
| POST | `/api/events/{id}/add-seats` | Add seats to an event (Admin) |
| POST | `/api/events/{id}/book` | Book event tickets |
| GET | `/api/bookings/me` | View personal bookings |
| POST | `/api/bookings/{id}/cancel` | Cancel a booking |

*Application Screenshots

The following screenshots show the main pages and workflows of the application.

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


*My Development Approach*

I approached this project by dividing the work into smaller parts rather than trying to develop the entire application at once.

I started with the backend structure, database configuration, and user authentication. After that, I worked on event management and booking functionality, including the validations needed to maintain correct seat availability.

Once the main backend functionality was working, I connected it to the React frontend and developed the user and administrator pages.

I also used automated tests to check the API behaviour and identify problems during development. I worked through errors step by step and tested the application as I added new functionality.

This process helped me understand how different parts of a full-stack application communicate with each other.

*My AI Usage*

I used ChatGPT as a learning and development assistant during this assessment.

My main uses of AI assistance included:

- Understanding the assessment requirements and breaking them into manageable tasks.
- Learning and clarifying FastAPI, React, PostgreSQL, SQLAlchemy, and API concepts.
- Understanding error messages and debugging issues during development.
- Discussing test cases and improving validation logic.
- Reviewing implementation approaches and understanding how different components work together.
- Preparing project documentation and setup instructions.

I did not treat AI suggestions as a replacement for testing or understanding the application. I used them as guidance, worked through the implementation, ran the application locally, and checked the functionality through API tests and the frontend.

The development process helped me improve my understanding of backend development, database operations, frontend integration, authentication, and automated testing.

The AI conversation links related to this project are maintained in the `prompts/` directory.

*Future Improvements*

There are several improvements I would like to explore in future versions:

- Deploy the application to a cloud platform.
- Integrate a secure payment gateway.
- Add email notifications for booking confirmations and cancellations.
- Introduce automated frontend testing.
- Improve the application with additional event discovery and management features.

*Conclusion*

Building this Event Ticket Booking System gave me an opportunity to work on a complete full-stack application rather than focusing on only one part of development.

I gained practical experience in building REST APIs, connecting a React frontend to a PostgreSQL database, implementing authentication, handling ticket reservations, and writing automated tests.

More importantly, I learned how to approach a development task step by step, troubleshoot problems, and improve an application through testing.

I consider this project a valuable learning experience and a foundation for developing more complex software applications.

*Author*

Developed by **Nikhitha Mandala**

As part of the Incubyte Software Engineering Assessment.

**GitHub Repository:**  
https://github.com/NikhithaMandalaa/Kata-Event-Ticket-Booking-System

