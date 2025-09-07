@echo off
REM Activate Python 3.10 virtual environment and install dependencies

call MINI\deep-fake-detection-1\venv\Scripts\activate

pip install -r MINI\deep-fake-detection-1\requirements.txt

echo.
echo Virtual environment activated and dependencies installed.
pause
