# BekeshDastan_SkyRoute_A4

**Bekesh Dastan · Assignment 4 · Advanced Selenium WebDriver**

This project refactors the Assignment 2 Boston to London booking test using the Page Object Model (POM). It runs on [BlazeDemo](https://blazedemo.com/) with fictional passenger and payment data. Use only the supplied training data. No Social server or Docker setup is required.

## Quick start

On Windows, install Microsoft Edge and Python 3.13. Extract the archive and open PowerShell inside the project folder. An internet connection is required. Selenium Manager normally resolves the Edge driver automatically. If you have a matching driver installed, set EDGE_DRIVER to the full path to msedgedriver.exe.

~~~powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest --demo
~~~

Use --demo to show Edge and pause for two seconds after each screenshot. Use --headed to show Edge without presentation pauses. Omit both options for the headless run.

## Project structure

| File | Responsibility |
| --- | --- |
| pages/base_page.py | Wait for visible fields and clickable buttons, select options and replace input text. |
| pages/home_page.py | Open BlazeDemo, choose the two cities and navigate to the flight list. |
| pages/flights_page.py | Read the route heading and choose the first flight. |
| pages/purchase_page.py | Fill the form from a BookingDetails instance and submit it. |
| pages/confirmation_page.py | Read the heading and the reservation ID from the confirmation table. |
| tests/test_booking.py | Supply test data, sequence page actions and assert expected results. |
| tests/conftest.py | Manage the Edge session, screenshots and pytest-html output. |

## Evidence and scope

Open evidence.html in a browser for the saved run and its four screenshots. Each new run writes latest.html. The written report is available as a PDF.

The test checks both tab titles, the route on the search results page, the passenger name, the confirmation heading and a nonempty reservation ID. It does not compare the route or prices across checkout screens. The report describes a discrepancy observed on the training site. The ID changes between runs.
