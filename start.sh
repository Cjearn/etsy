#!/bin/bash

# ANSI Color Codes
RED='\033[0;31m'
WHITE='\033[1;37m'
ORANGE='\033[0;33m' # Bash orange approximation
GREEN='\033[0;32m'
RESET='\033[0m'

echo -e "${ORANGE}==================================================${RESET}"
echo -e "${WHITE}      Welcome to Team Crazy SEO Rank Platform       ${RESET}"
echo -e "${ORANGE}==================================================${RESET}"
echo ""

# Check if Python3 is installed
if ! command -v python3 &> /dev/null
then
    echo -e "${RED}[ERROR] Python3 is not installed or not in your PATH.${RESET}"
    echo "Please install Python 3 using Homebrew (brew install python) or from https://www.python.org/downloads/"
    exit 1
fi

# Check if virtual environment exists
if [ ! -f "venv/bin/activate" ]; then
    echo -e "${WHITE}[INFO] Creating virtual environment...${RESET}"
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo -e "${RED}[ERROR] Failed to create virtual environment.${RESET}"
        exit 1
    fi
fi

# Activate Virtual Environment
echo -e "${WHITE}[INFO] Activating virtual environment...${RESET}"
source venv/bin/activate

# Install Requirements
echo -e "${WHITE}[INFO] Installing/Updating required packages...${RESET}"
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo -e "${RED}[ERROR] Failed to install requirements. Please check requirements.txt${RESET}"
    exit 1
fi

# Start the Flask app
echo -e "${GREEN}[SUCCESS] Ready to go!${RESET}"
echo -e "${WHITE}[INFO] Starting the server...${RESET}"
echo ""
echo "Leave this window open while using the platform."

# Open the browser after a short delay to allow Flask to start
(sleep 2 && open http://127.0.0.1:5000) &

# Run the app
python app.py
