# PC Builder

## Overview

PC Builder is a web application developed using Python and Django that allows users to create and manage custom PC configurations.

Users can create their own PC builds, set a budget, browse available computer components, and select components to add to their builds. The application also calculates the total cost of selected components and displays the remaining budget.

Administrators can manage the component catalog by adding new PC components.

## Screenshots
### Homepage
![alt text](image-4.png)

### Dashboard
![alt text](image-3.png)

### PC Builds List
![alt text](image-2.png)

### PC Builds Form
![alt text](image-5.png)

### Component Catalog (User View)
![alt text](image-8.png)

### Components Catalog (Admin View)
![alt text](image-6.png)

### Add Comoponent Form (Admin)
![alt text](image-7.png)

## Technologies Used

- Python
- Django
- PostgreSQL
- HTML
- CSS
- Django Templates
- Git and GitHub

## Features

- User registration, login and logout
- User authentication
- Personal user dashboard
- Create, view, update and delete PC builds
- Browse available PC components
- Search and filter components by category
- Add components to PC builds
- Remove components from PC builds
- Calculate total build cost
- Display remaining budget
- Admin-only component creation
- Responsive interface with dark theme and gradient styling

## Getting Started

### Prerequisites

Install:

- Python 3
- PostgreSQL
- Git

## Installation

### 1. Clone the repository

```bash
git clone BACKEND_REPOSITORY_URL
cd BACKEND_REPOSITORY_NAME
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the environment file

Create a `.env` file in the root directory:

```env
DB_NAME=your-database-name
DB_USER=your-database-user
DB_PASSWORD=your-database-password
DB_HOST=localhost
DB_PORT=5432
```

Make sure these variable names match your Django settings.

### 5. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Database Models

### User

The application uses Django's built-in User model for authentication and user management.

| Field | Type | Description |
|---|---|---|
| `username` | String | User's username |
| `email` | Email | User's email address |
| `password` | String | Hashed password |
| `is_staff` | Boolean | Determines administrator access |

### PCBuild

Stores the PC configurations created by users.

| Field | Type | Rules |
|---|---|---|
| `id` | Integer | Primary key |
| `name` | String | Required |
| `description` | Text | Description of the PC build |
| `purpose` | String | Intended use of the PC |
| `budget` | Decimal | User's build budget |
| `user` | Foreign Key | References User |
| `components` | Many-to-Many | References Component |

### Component

Stores the available PC components in the catalog.

| Field | Type | Rules |
|---|---|---|
| `id` | Integer | Primary key |
| `name` | String | Required |
| `category` | String | CPU, GPU, RAM, Motherboard, Storage, Power Supply, Case or Cooling |
| `brand` | String | Component manufacturer |
| `price` | Decimal | Component price |
| `specifications` | Text | Component specifications |
| `image` | URL | Optional component image |

## User Stories

- A user is allowed to create an account.
- A user is allowed to log in and log out of their account.
- A user is allowed to access their personal dashboard.
- A user is allowed to create a new PC build.
- A user is allowed to view their PC builds.
- A user is allowed to update their PC build information.
- A user is allowed to delete their own PC builds.
- A user is allowed to set a budget for their PC build.
- A user is allowed to browse available PC components.
- A user is allowed to search for PC components.
- A user is allowed to filter components by category.
- A user is allowed to add components to their PC build.
- A user is allowed to remove components from their PC build.
- A user is allowed to view the total cost of their selected components.
- A user is allowed to view the remaining budget of their PC build.
- An administrator is allowed to add new components to the component catalog.

## Entity Relationships

The application contains three main models:

- **User:** Can create multiple PC builds.
- **PCBuild:** Belongs to one user and can contain multiple components.
- **Component:** Can be included in multiple PC builds.

### ERD
![alt text](pc_building_ERD.png)
## Future Improvements

- Display component images and detailed specifications.
- Improve PC build summaries.
- Add more component filtering options.
- Improve the overall user interface and experience.