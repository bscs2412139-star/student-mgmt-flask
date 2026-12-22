# EC2 Deployment Notes
1. Update apt and install git, python3, python3-venv, python3-pip.
2. Clone the repository and create a virtual environment.
3. Install dependencies: pip install -r requirements.txt
4. Run with Gunicorn: gunicorn --bind 0.0.0.0:5000 app:app
