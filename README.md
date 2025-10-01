Task Manager API

A professional RESTful API built with FastAPI and PostgreSQL, showcasing full CRUD (Create, Read, Update, Delete) operations.
It demonstrates backend engineering practices including modular code design, schema validation with Pydantic, persistence with SQLAlchemy ORM, structured logging, and testing with pytest.


Features:
• Create tasks with title, description, due date, and status
• Read all tasks or fetch a single task by ID
• Update tasks (title, description, due date, status)
• Delete tasks
• Data validation with Pydantic
• Persistence using PostgreSQL + SQLAlchemy ORM
• Interactive documentation via Swagger UI at /docs
• Unit tests with pytest and FastAPI TestClient
• Structured logging



Setup and run:

# 1. Clone the Repository
git clone https://github.com/xsway527/task-manager-api.git
cd task-manager-api

# 2. Create a Virtual Environment
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows

# 3. Install Dependencies
pip install -r requirements.txt

# 4. Create .env file in project root
cat <<EOF > .env
DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
EOF

# Make sure your database exists
createdb your_db_name

# 5. Run the Application
uvicorn main:app --reload



To use:

# Create Task
curl -X POST "http://127.0.0.1:8000/tasks" \
     -H "Content-Type: application/json" \
     -d '{"title": "Write README", "description": "Polish project documentation", "completed": false}'

# Get All Tasks
curl -X GET "http://127.0.0.1:8000/tasks"

# Get Single Task
curl -X GET "http://127.0.0.1:8000/tasks/1"

# Update Task
curl -X PUT "http://127.0.0.1:8000/tasks/1" \
     -H "Content-Type: application/json" \
     -d '{"completed": true}'

# Delete Task
curl -X DELETE "http://127.0.0.1:8000/tasks/1"



