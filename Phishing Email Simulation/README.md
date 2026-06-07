# Phishing Email Awareness Simulation

## Project Overview

The Phishing Email Awareness Simulation is a cybersecurity awareness project developed using Python and Streamlit. The application presents users with a series of phishing and legitimate emails and asks them to identify whether each email is genuine or malicious.

The project helps users understand common phishing techniques and improve their ability to recognize suspicious emails.

## Objective

To create a controlled phishing simulation that tests user awareness of phishing attacks, tracks responses, identifies vulnerabilities in email recognition, and provides guidance on phishing prevention.

## Features

* Displays realistic phishing and legitimate emails.
* Allows users to classify emails as Phishing or Legitimate.
* Calculates and displays the user's awareness score.
* Stores user results in a CSV file.
* Provides phishing prevention tips after completion.
* Interactive web interface built with Streamlit.

## Technologies Used

* Python
* Streamlit
* Pandas

## Project Structure

Phishing Email Simulation/
│
├── app.py
├── phishing_emails.py
├── results.csv
├── requirements.txt
└── README.md

## How It Works

1. User enters their name.
2. The system displays one email at a time.
3. The user identifies whether the email is Phishing or Legitimate.
4. The application verifies the response.
5. After all emails are completed, the final score is displayed.
6. Results are saved in `results.csv`.
7. Phishing prevention tips are shown to the user.

## Installation

Install the required packages:

pip install -r requirements.txt

## Running the Application

Start the application using:

python -m streamlit run app.py

The application will open automatically in your web browser.

## Learning Outcomes

* Understanding phishing attack techniques.
* Identifying suspicious email characteristics.
* Recognizing common social engineering tactics.
* Improving cybersecurity awareness.
* Learning best practices for phishing prevention.

## Future Enhancements

* Add more phishing scenarios.
* Generate detailed user reports.
* Display phishing indicators for each email.
* Add graphical analytics and dashboards.
* Integrate database storage for results.

## Author

Giona Jasley

Phishing Email Awareness Simulation