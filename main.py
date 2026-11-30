
import os
from groq import Groq
from dotenv import load_dotenv
from pydantic import ValidationError
from schema import ComplaintOutput

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-120b"

with open("prompts/v2.txt", "r", encoding="utf-8") as file:
    prompt_template = file.read()


def triage_complaint(complaint):

    prompt = prompt_template.replace("{complaint}", complaint)

    for attempt in range(2):
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )

            output = response.choices[0].message.content

            result = ComplaintOutput.model_validate_json(output)

            return result

        except (ValidationError, ValueError) as error:
            print(f"Invalid output. Attempt {attempt + 1}: {error}")

            if attempt == 1:
                return None

        except Exception as error:
            print(f"Error: {error}")
            return None

    return None


print("\n===== EQUIPMENT COMPLAINT TRIAGER =====")

complaint = input("\nEnter equipment complaint: ")

result = triage_complaint(complaint)

if result:
    print("\n===== TRIAGE RESULT =====")
    print(result.model_dump_json(indent=2))
else:
    print("\nUnable to process complaint.")
