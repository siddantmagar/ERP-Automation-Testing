<h1>ERP Automation Testing Framework</h1>
<h3>Overview</h3>
<p>
This project is an internal automation framework built to reduce repetitive manual testing effort for our ERP system.

Currently, it automates:

ERP login flow

Verification of successful login using UI checks

HTML test report generation

Secure handling of credentials (no passwords in code) </p>
<ul>
  Technologies Used
  <li>
  Python 3</li>

<li>Playwright – Browser automation</li>

<li>PyTest – Test execution framework</li>

<li>pytest-html – HTML test reports</li>

<li>python-dotenv – Secure environment configuration</li>

</ul>

Activate virtual environment

Windows (CMD):
venv\Scripts\activate

Run all tests
python -m pytest


Run tests with HTML report
python -m pytest --html=reports/report.html --self-contained-html
