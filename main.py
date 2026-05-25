import csv
from pathlib import Path
from openai import OpenAI

client = OpenAI(
    api_key="api_key="YOUR_API_KEY"
)

Path("messages").mkdir(exist_ok=True)

with open("contacts.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["name"]
        company = row["company"]

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "user",
                    "content": f"""
Write a short, professional outreach email.

Recipient name: {name}
Company: {company}

The email should be friendly, concise, and mention that I build AI automation tools for internal workflows.
"""
                }
            ]
        )

        message = response.choices[0].message.content

        filename = Path("messages") / f"{name}.txt"

        with open(filename, "w", encoding="utf-8") as out_file:
            out_file.write(message)

        print(f"Saved: {filename}")