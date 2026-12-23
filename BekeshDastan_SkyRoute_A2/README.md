# BekeshDastan_SkyRoute_A2

**Bekesh Dastan · Assignment 2 · Selenium WebDriver**

Open **Evidence.html** in a browser to review the recorded run offline. It includes seven screenshots. Each new pytest run writes report.html and leaves Evidence.html intact.

| Requirement | Points available | Implementation |
| --- | ---: | --- |
| Search | 20 | test_search_people checks an unknown username, finds @bd_a2_traveler and opens the matching profile. |
| Login and logout | 30 | test_login_logout checks the signed-in identity and verifies that a protected URL redirects to login after logout. |
| Flight reservation | 40 | test_book_flight selects Boston to London on [BlazeDemo](https://blazedemo.com/), enters fictitious passenger and payment data and verifies the page title, heading and reservation ID. |
| CSS selectors | 5 | The search field, profile link, sign-in button and logout button use By.CSS_SELECTOR. |
| XPath | 5 | The matching profile, first flight and reservation ID use By.XPATH. |

## Run on Windows

Use PowerShell in the extracted project folder. Install Python 3.13 and Microsoft Edge. The first run needs internet access for dependencies and Selenium Manager. The flight test needs internet access on every run.

~~~powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
~~~

If EdgeDriver is already installed, set the optional EDGE_DRIVER environment variable to its full executable path. Otherwise Selenium Manager resolves the driver.

### Start Social for the two local tests

When working from a Git clone, run these lines from the assignment folder before the Docker commands below. They point Compose to the repository root and the lab Dockerfile. Skip them for the standalone archive.

~~~powershell
$env:SOCIAL_SRC = ".."
$env:LAB_DOCKERFILE = "BekeshDastan_SkyRoute_A2/lab.Dockerfile"
~~~

The **full archive** includes the Social source in the social folder. Start Docker Desktop with Linux containers and run these commands once the engine is ready. The user service builds one shared image for all six Go services.

~~~powershell
docker compose build user frontend
docker compose up -d --no-build --wait
~~~

Open http://127.0.0.1:18320/login to check that the page loads. Port 18320 must be free before starting the lab. The database is disposable. Finish with the following command when the demonstration is over.

~~~powershell
docker compose down
~~~

The **compact archive** contains the tests and evidence. It uses an already running local Social test instance at http://127.0.0.1:18320 by default. To use a different local port, set the URL before starting pytest.

~~~powershell
$env:SOCIAL_URL = "http://localhost:3000"
~~~

Use a disposable local instance with email confirmation disabled and /api routed through the frontend. The module fixture registers bd_a2_tester and bd_a2_traveler via the local API. It accepts an existing account on a repeat run. Both sign-ins, the search, navigation and logout happen in Edge. Each test starts with a fresh browser session.

### Run the tests

~~~powershell
.\.venv\Scripts\python.exe -m pytest tests/test_social.py tests/test_flight.py --headed
~~~

Omit --headed to run in the background. To run just the flight scenario without Social or Docker, use the following command.

~~~powershell
.\.venv\Scripts\python.exe -m pytest tests/test_flight.py --headed
~~~

The flight scenario uses a training site and synthetic data. Never enter actual payment information. The two title checkpoints are **BlazeDemo** and **BlazeDemo Confirmation**. Explicit waits check page state before interaction. If a test fails during a browser action, check the traceback and screenshot in report.html.
