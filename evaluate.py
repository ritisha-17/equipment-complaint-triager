
import os
import csv
import time
from groq import Groq
from dotenv import load_dotenv
from schema import ComplaintOutput

# Load API key
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-120b"

# Load prompt V1
with open("prompts/v1.txt", "r", encoding="utf-8") as file:
    prompt_template = file.read()


def normalize(value):
    return str(value or "").strip().lower()


# Generate and validate LLM output
def process_complaint(complaint):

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

        except Exception as error:
            print(f"Attempt {attempt + 1} failed: {error}")

    return None


# Read CSV samples
with open("test_samples.csv", "r", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    if reader.fieldnames is None:
        raise ValueError("CSV file is empty!")

    reader.fieldnames = [
        name.strip().lower() for name in reader.fieldnames
    ]

    required_columns = [
        "complaint", "equipment", "urgency",
        "hospital", "next_action"
    ]

    missing = set(required_columns) - set(reader.fieldnames)

    if missing:
        raise ValueError(
            f"Missing CSV columns: {missing}. "
            f"Found: {reader.fieldnames}"
        )

    samples = list(reader)


# Process all complaints
results = []
correct = 0

for index, sample in enumerate(samples, start=1):

    print(f"Testing sample {index}/{len(samples)}...")

    prediction = process_complaint(sample["complaint"])

    actual = {
        "equipment": sample["equipment"],
        "urgency": sample["urgency"],
        "hospital": sample["hospital"] or None,
        "next_action": sample["next_action"]
    }

    if prediction:

        predicted = prediction.model_dump()

        row_correct = all(
            normalize(predicted[key]) == normalize(actual[key])
            for key in actual
        )

        if row_correct:
            correct += 1

        results.append({
            "sample": index,
            "complaint": sample["complaint"],
            "predicted": str(predicted),
            "expected": str(actual),
            "correct": row_correct
        })

    else:

        results.append({
            "sample": index,
            "complaint": sample["complaint"],
            "predicted": "INVALID OUTPUT",
            "expected": str(actual),
            "correct": False
        })

    time.sleep(1)


# Calculate accuracy
total = len(samples)

accuracy = (correct / total) * 100 if total else 0


# Save results
with open("accuracy.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = [
        "sample", "complaint", "predicted",
        "expected", "correct"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(results)

    writer.writerow({
        "sample": "Overall Accuracy",
        "complaint": "",
        "predicted": f"{accuracy:.2f}%",
        "expected": "",
        "correct": ""
    })


print("\n========== TEST RESULTS ==========")
print(f"Total samples: {total}")
print(f"Correct predictions: {correct}")
print(f"Incorrect predictions: {total - correct}")
print(f"Overall accuracy: {accuracy:.2f}%")
print("Results saved in accuracy.csv")
