@echo off
echo Setting up Comprehensive Automation Suite...
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
echo Setup Complete! Run 'python main.py' to start.
pause