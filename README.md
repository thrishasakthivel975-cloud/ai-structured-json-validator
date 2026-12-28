# AI Structured JSON Validator

## Project Overview
This project uses Generative AI to convert a normal text description into structured JSON data.

The generated JSON is validated using Pydantic before it is returned. If validation fails, the program asks the AI model to correct the output and retries.

## Features
- Generates structured JSON using an AI model.
- Defines a clear data schema.
- Validates output using Pydantic.
- Rejects invalid data.
- Retries when validation fails.
- Returns typed and validated data.

## Technologies Used
- Python
- OpenAI API
- Pydantic
- JSON

## Project Structure
```text
ai-structured-json-validator/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

1. Clone this repository:

```bash
git clone https://github.com/thrisasakthivel975-cloud/ai-structured-json-validator.git
```

2. Open the project folder:

```bash
cd ai-structured-json-validator
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your OpenAI API key:

```text
OPENAI_API_KEY=your_api_key_here
```

Keep your actual API key private. Never upload the `.env` file to GitHub.

## Run the Project

```bash
python main.py
```

Enter a task description when prompted.

## Example JSON Output

```json
{
    "title": "Prepare Project Report",
    "summary": "Complete the project report and review the final content.",
    "priority": "High",
    "tags": ["Project", "Report"],
    "estimated_minutes": 60
}
```

## Validation and Retry Process

1. The AI model generates JSON output.
2. Pydantic checks the output against the defined schema.
3. Invalid output is rejected.
4. The program retries with validation feedback, up to three attempts.
5. If validation succeeds, typed data is returned. Otherwise, an error is raised.

## Conclusion

This project demonstrates how Generative AI can produce structured JSON data that Python applications can validate and use reliably.
