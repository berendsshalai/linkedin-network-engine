<div align="center">

&#x20; <img src="./assets/banner.jpg" alt="LinkedIn Network Engine Banner" width="100%" />

</div>



<br />



<div align="center">



\[!\[Python](https://shields.io)](https://python.org)

\[!\[Selenium](https://shields.io)](https://selenium.dev)

\[!\[Status](https://shields.io)](https://github.com/berendsshalai)



</div>



\# Grow and Clean Your LinkedIn Network on Autopilot



Building a strong LinkedIn network takes hours of repetitive clicking—and leaving hundreds of unanswered invitations sitting in your inbox hurts your account health.



\*\*LinkedIn Network Engine\*\* gives you two simple, hands-free tools that run directly in your own Chrome browser so you can expand your reach and keep your pending invites spotless without thinking about it.



\---



\## What These Tools Do For You



| Tool | File | What It Solves |

| :--- | :--- | :--- |

| \*\*1. Smart Network Expander\*\* | `send\_connections.py` | Automatically scrolls through your \*\*My Network\*\* suggestions and sends connection requests at a natural, human-paced rhythm. |

| \*\*2. Pending Invite Cleaner\*\* | `withdraw\_invites.py` | Scans your \*\*Sent Invitations\*\* list and automatically withdraws old, unaccepted requests once they pass your chosen time limit. |



\---



\## Quick Start Guide (No Coding Required)



\### 1. Install Python \& Chrome

Make sure you have \*\*Google Chrome\*\* and \*\*Python 3\*\* installed on your computer.

\* Download Python here: \[python.org/downloads](https://python.org) \*(Check the box that says \*\*"Add Python to PATH"\*\* during installation).\*



\### 2. Download This Project

Click the green \*\*`<> Code`\*\* button at the top of this page and select \*\*Download ZIP\*\*, then unzip the folder onto your Desktop.



\### 3. Install the Browser Helper

Open your computer's \*\*Terminal\*\* (Mac) or \*\*Command Prompt\*\* (Windows), navigate to the unzipped folder, and run:

```bash

pip install -r requirements.txt

```



\---



\## How to Run Each Tool



\### Option A: Expand Your Connections (`send\_connections.py`)

1\. Run the script in your terminal:

&#x20;  ```bash

&#x20;  python send\_connections.py

&#x20;  ```

2\. A Chrome window will open. \*\*Log into your LinkedIn account\*\* as usual.

3\. Click \*\*My Network\*\* in the top navigation bar so you see people with \*\*Connect\*\* buttons.

4\. Go back to your terminal window and press \*\*ENTER\*\*. The script will begin sending requests and scrolling automatically.



\### Option B: Withdraw Unaccepted Invites (`withdraw\_invites.py`)

1\. Run the script in your terminal:

&#x20;  ```bash

&#x20;  python withdraw\_invites.py

&#x20;  ```

2\. \*\*Log into LinkedIn\*\* in the Chrome window that opens.

3\. Navigate to \*\*My Network\*\* → \*\*Manage\*\* (next to Invitations) → \*\*Sent\*\*.

4\. Return to your terminal and press \*\*ENTER\*\*. Any invite older than your set threshold (`MIN\_AGE\_MINUTES`) will be withdrawn automatically.



> \*\*Tip:\*\* Want to change how long an invite waits before being withdrawn? Open `withdraw\_invites.py` in Notepad or any text editor and change `MIN\_AGE\_MINUTES = 5` at the top to `10080` (for 7 days) or `43200` (for 30 days).



\---



\## Built-In Safety \& Control

\* \*\*You Stay in Control:\*\* You log in manually—your password is never stored or shared anywhere.

\* \*\*Human-Paced Delays:\*\* Built-in pauses between clicks prevent rapid-fire behavior.

\* \*\*Instant Stop:\*\* Press `Ctrl + C` in your terminal at any moment to stop the script immediately.



\---



\## Roadmap \& Upcoming Updates

More updates to follow, including:

\* \[ ] Daily connection cap controls for effortless background runs

\* \[ ] Personalized connection note templates

\* \[ ] Keyword \& industry filtering for targeted outreach



\---



<div align="center">

&#x20; Built by <a href="https://github.com/berendsshalai"><strong>Sha-Lai Berends</strong></a> • Operations \& Workflow Automation

</div>



