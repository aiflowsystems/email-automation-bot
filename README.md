\# AI Email Automation Bot



An AI-powered automation tool that reads contact information from a CSV file, generates personalized outreach messages using OpenAI, and saves each message as an individual text file.



\## Features



\- Reads contacts from a CSV file

\- Generates personalized messages with AI

\- Creates a separate message for each contact

\- Automatically organizes outputs in a dedicated folder

\- Supports batch processing

\- Uses dynamic file generation



\## Technologies Used



\- Python

\- OpenAI API

\- CSV Processing

\- File Handling

\- Pathlib

\- AI Text Generation



\## Workflow



1\. Read contacts from `contacts.csv`

2\. Loop through each contact

3\. Send contact information to OpenAI

4\. Generate a personalized outreach message

5\. Save the message in the `messages` folder

6\. Repeat for all contacts



\## Example Input



```csv

name,email,company

Adam,adam@example.com,OpenAI

Mohammed,mo@example.com,RemoteOK

Sara,sara@example.com,TechCorp

```



\## Example Output Structure



```text

email-automation-bot/

│

├── contacts.csv

├── main.py

├── README.md

└── messages/

&#x20;   ├── Adam.txt

&#x20;   ├── Mohammed.txt

&#x20;   └── Sara.txt

```



\## Example Generated Message



```text

Hello Adam,



I noticed your work at OpenAI and wanted to reach out.



I build AI automation tools that help businesses streamline internal workflows and improve productivity.



Best regards,

Adam

```



\## Future Improvements



\- Real email sending

\- Gmail integration

\- Custom message templates

\- Lead tracking

\- AI follow-up generation

\- CRM integration



\## Author



Built by aiflowsystems

