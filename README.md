\# AI Marketing Automation Toolkit



A Python-based AI Marketing Automation Toolkit prototype that combines lead management, AI-assisted marketing content generation, human approval workflows, and report generation in one local dashboard.



Built with Python, Streamlit, SQLite, and Ollama.



\## Project Overview



The AI Marketing Automation Toolkit is a local prototype designed to demonstrate how AI can support everyday marketing tasks.



It brings together lead organization, marketing email drafting, social media content creation, and workflow automation in a single dashboard.



The project uses a locally running AI model through Ollama, allowing content generation without requiring paid AI API credits.



\## Features



\### 1. Lead Management

\- Add and organize marketing leads.

\- Store names, email addresses, and company information.

\- Track lead statuses.

\- Export lead records as CSV files.



\### 2. Email Marketing Agent

\- Generate marketing email drafts.

\- Personalize email greetings using lead information.

\- Review and edit generated email content.

\- Approve email drafts through a human review process.

\- Store approved email drafts in SQLite.



\### 3. AI Content Creation Agent

\- Generate LinkedIn posts.

\- Create Instagram captions.

\- Generate Facebook posts.

\- Draft marketing slogans and product descriptions.

\- Select a target audience and writing tone.

\- Use verified product information as content input.



\### 4. Marketing Workflow Automation

\- Run email and social media content generation together.

\- Combine multiple marketing components in one workflow.

\- Generate downloadable workflow reports.



\### 5. Human Approval and History

\- Review generated email and LinkedIn drafts.

\- Approve workflow content before use.

\- Save approved workflow drafts permanently.

\- View previous email and workflow approval records.



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Core application logic |

| Streamlit | Interactive dashboard |

| SQLite | Local database |

| Ollama | Local AI model integration |

| Gemma 3 1B | Local content generation model |

| Requests | Communication with Ollama |

| CSV | Lead data export |

| Git and GitHub | Version control and project hosting |



\## Project Structure



```text

ai-marketing-automation/

│

├── agents/

├── workflows/

├── integrations/

├── data/

├── dashboard/

├── tests/

├── reports/

│

├── app.py

├── database.py

├── email\_agent.py

├── content\_agent.py

├── workflow.py

├── .gitignore

└── README.md

```



\## Installation



\### Requirements



\- Python 3.12 or compatible version

\- Git

\- Ollama

\- Gemma 3 1B model



\### 1. Clone the repository



```bash

git clone https://github.com/Oduanyo/ai-marketing-automation.git

```



\### 2. Enter the project directory



```bash

cd ai-marketing-automation

```



\### 3. Create a virtual environment



```bash

python -m venv venv

```



\### 4. Activate the environment



Windows PowerShell:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 5. Install dependencies



```bash

python -m pip install streamlit requests

```



\### 6. Install and start Ollama



Download Ollama from:



https://ollama.com/



Pull the local model:



```bash

ollama pull gemma3:1b

```



Make sure Ollama is running before generating AI content.



\### 7. Start the dashboard



```bash

python -m streamlit run app.py

```



The application should open in your browser.



\## How It Works



1\. Add marketing leads to the dashboard.

2\. Select a lead and generate a marketing email.

3\. Review and approve the email draft.

4\. Generate social media content using the local AI model.

5\. Run the complete marketing workflow.

6\. Review and approve both workflow drafts.

7\. Save and download generated workflow reports.

8\. View historical approval records.



\## Important Notes



This project is a learning and portfolio prototype.



\- It does not send emails automatically.

\- It does not publish social media posts.

\- AI-generated content requires human review.

\- Lead records are stored locally in SQLite.

\- Content generation uses a locally running Ollama model.

\- Automated lead acquisition, CRM integrations, campaign analytics, and live marketing performance tracking are not currently implemented.



\## Future Improvements



Potential future development includes:



\- CRM integrations.

\- Automated lead acquisition.

\- Email service integrations.

\- Social media publishing integrations.

\- Advanced multi-agent orchestration.

\- Campaign analytics and performance tracking.

\- Automated testing and improved error handling.



\## Author



\*\*Oduanyo\*\*



GitHub: https://github.com/Oduanyo



\## License



This project is currently published as a portfolio prototype. No open-source license has been added yet.

