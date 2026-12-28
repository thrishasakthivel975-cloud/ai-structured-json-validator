
import os
import json
from typing import Literal

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ConfigDict, Field, ValidationError

load_dotenv()

MAX_RETRIES = 3


# 1. Define the expected JSON structure
class TaskOutput(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    title: str = Field(min_length=3, max_length=100)
    summary: str = Field(min_length=10, max_length=500)
    priority: Literal["Low", "Medium", "High"]
    tags: list[str] = Field(min_length=1, max_length=5)
    estimated_minutes: int = Field(ge=1, le=600)


# 2. Ask the AI model to generate structured JSON
def generate_task(user_input: str) -> TaskOutput:
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing. Add it to your .env file.")

    client = OpenAI(api_key=api_key)

    schema = json.dumps(TaskOutput.model_json_schema(), indent=2)
    error_feedback = ""

    for attempt in range(1, MAX_RETRIES + 1):
        prompt = f"""
Create a task description from this input:

{user_input}

Return a JSON object matching this schema:
{schema}

Do not include extra fields.
{error_feedback}
"""

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You generate accurate JSON data only."
                    },
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )

            raw_output = response.choices[0].message.content

            if not raw_output:
                raise ValueError("The model returned an empty response.")

            # 3. Validate the JSON against the schema
            validated_data = TaskOutput.model_validate_json(raw_output)

            print(f"\nValid output received on attempt {attempt}.")
            return validated_data

        except (ValidationError, ValueError) as error:
            error_feedback = (
                f"\nYour previous output failed validation. "
                f"Correct these errors and try again:\n{error}"
            )
            print(f"Attempt {attempt} failed: {error}")

    raise RuntimeError(
        f"Could not generate valid structured output after {MAX_RETRIES} attempts."
    )


# 4. Run the program
if __name__ == "__main__":
    print("AI Structured JSON Validator")
    print("1. Live AI Mode")
    print("2. Offline Validation Test")

    choice = input("Choose an option (1 or 2): ")

    if choice == "2":
        sample_data = {
            "title": "Prepare Project Report",
            "summary": "Complete the internship project report.",
            "priority": "High", 
            "tags": ["AI", "Internship"],
            "estimated_minutes": 60
        }

        try:
            result = TaskOutput.model_validate(sample_data)
            print("\nValidation Successful!")
            print(result.model_dump_json(indent=4))

        except ValidationError as error:
            print("Validation Failed!")
            print(error)

    elif choice == "1":
        user_text = input("Enter a task description: ")

        try:
            result = generate_task(user_text)
            print("\nValidated JSON Output:")
            print(result.model_dump_json(indent=4))

        except Exception as error:
            print(f"\nError: {error}")

    else:
        print("Invalid choice. Please select 1 or 2.")
