Pilot

Pilot is an AI-powered career assistant built with React, FastAPI, LangChain, and OpenAI. It helps users by providing AI-assisted career guidance through a simple web interface.

Features

* AI chat assistant
* Context-aware responses using RAG
* FastAPI backend
* React + Vite frontend
* ChromaDB vector storage
* OpenAI embeddings

Tech Stack

Frontend

* React
* Vite
* JavaScript

Backend

* FastAPI
* LangChain
* LangGraph
* ChromaDB
* OpenAI API

Project Structure

Pilot/
├── backend/
│   ├── api/
│   ├── embeddings/
│   ├── memory/
│   ├── models/
│   ├── tools/
│   ├── .env
│   └── main.py
├── src/
├── public/
├── package.json
└── README.md

Installation

Clone the repository:

git clone https://github.com/naveen02y/pilot.git
cd pilot

Install frontend dependencies:

npm install

Install backend dependencies:

pip install -r backend/requirements.txt

Create a .env file inside the backend folder:

OPENAI_API_KEY=your_openai_api_key

Running the Project

Start the backend:

python3 -m uvicorn backend.main:app --reload

The backend will run at:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

Start the frontend in another terminal:

npm run dev

The frontend will usually be available at:

http://localhost:5173

Future Improvements

* User authentication
* Chat history
* Resume upload
* Better retrieval and search
* Deployment support

Contributing

If you’d like to contribute, feel free to fork the repository and submit a pull request.

License

This project is for learning and development purposes.

Author

Naveen Kumar

GitHub: https://github.com/naveen02y
