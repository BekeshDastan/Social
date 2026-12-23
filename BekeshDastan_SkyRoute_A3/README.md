# BekeshDastan_SkyRoute_A3

**Bekesh Dastan · Assignment 3 · Advanced Selenium WebDriver**

The PDF report describes one recorded run. Open **evidence.html** in a browser for the original pytest output with embedded screenshots. New runs write **latest.html**.

| Assignment requirement | Points available | Test evidence |
| --- | ---: | --- |
| Implicit, explicit and fluent waits | 25 | TC01 checks required fields, TC02 opens a profile and TC03 polls for a search result. |
| Actions class | 25 | TC04 uses Selenium ActionChains to correct an email and submit with Enter. |
| Select class | 25 | TC05 chooses cities by index, visible text and value, then checks the results. |
| Test report | 25 | Word, PDF and self-contained HTML with screenshots. |

## Install on Windows

Use Python 3.13, Microsoft Edge and PowerShell. Run the following commands in the extracted project directory.

~~~powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
~~~

Selenium Manager resolves the browser driver on the first run. To use an installed EdgeDriver, set EDGE_DRIVER to its full executable path. Internet access is required for installation and for TC05.

## Start Social for TC01 through TC04

When working from a Git clone, run these lines from the assignment folder before the Docker commands below. Skip them for the standalone archive or an existing lab.

~~~powershell
$env:SOCIAL_SRC = ".."
$env:LAB_DOCKERFILE = "BekeshDastan_SkyRoute_A3/lab.Dockerfile"
~~~

If the local Social lab from Assignment 2 is already running at http://127.0.0.1:18320/login, skip this step. Otherwise, use the Git clone or the archive containing the social folder. Start Docker Desktop in Linux container mode and make sure port 18320 is free.

~~~powershell
docker compose build user frontend
docker compose up -d --no-build --wait
~~~

Open http://127.0.0.1:18320/login to check readiness. The database is temporary. Only the user service needs to build the shared backend image. The remaining Go services reuse it.

For a different disposable local installation, set SOCIAL_URL to the frontend origin, for example http://localhost:3000. The frontend must serve /api and allow immediate sign-in after registration. The tests prepare bd_a3_tester and bd_a3_pilot through the local API. Existing fixture accounts can be reused. Do not use a production database.

## Run the suite

~~~powershell
.\.venv\Scripts\python.exe -m pytest tests/test_social.py tests/test_select.py --demo
~~~

The --demo option shows Edge and pauses for two seconds at each screenshot. The --headed option shows Edge without presentation pauses. Omit both for headless execution. These options leave the assertions unchanged.

To run a single feature, use the corresponding command.

~~~powershell
.\.venv\Scripts\python.exe -m pytest tests/test_social.py -k wait
.\.venv\Scripts\python.exe -m pytest tests/test_social.py -k action_chains --demo
.\.venv\Scripts\python.exe -m pytest tests/test_select.py --demo
~~~

TC05 runs independently of Social and ends at the flight list. Each test uses a new browser session. TC01 resets the implicit timeout before waiting for visibility. TC03 configures WebDriverWait with a predicate, a polling interval and ignored exceptions to demonstrate fluent waiting in Python.

After the demonstration, if you started the included lab, run the following command from the same directory.

~~~powershell
docker compose down
~~~
