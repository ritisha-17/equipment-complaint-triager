@'
# Equipment Complaint Triager

## Project Overview
An AI-based tool that converts free-text hospital equipment complaints into structured JSON outputs.

## Objectives
- Identify the equipment mentioned in a complaint.
- Classify urgency as low, medium, or high.
- Extract the hospital name.
- Suggest the next action.

## Technologies Used
- Python
- Groq API
- Pydantic
- Prompt Engineering
- CSV

## Key Features
- Structured JSON generation
- Pydantic schema validation
- Automatic retry for invalid outputs
- Few-shot prompting
- Prompt version comparison
- Accuracy evaluation using 20 test samples

## Prompt Evaluation

| Version | Correct Predictions | Accuracy |
|---|---:|---:|
| V1 | 11/20 | 55% |
| V2 | 14/20 | 70% |

V2 improved accuracy by 15 percentage points.

## Project Structure
- main.py – Complaint triager CLI
- schema.py – Pydantic output schema
- evaluate.py – V1 evaluation
- evaluate_v2.py – V2 evaluation
- prompts/ – Prompt versions
- test_samples.csv – 20 test samples
- accuracy.csv – V1 results
- accuracy_v2.csv – V2 results

## Setup and Execution

1. Install dependencies:
   pip install -r requirements.txt

2. Create a .env file and add your Groq API key:
   GROQ_API_KEY=your_api_key

3. Run the CLI:
   python main.py

4. Run evaluations:
   python evaluate.py
   python evaluate_v2.py

## Output Format
{
  "equipment": "MRI machine",
  "urgency": "high",
  "hospital": "City Hospital",
  "next_action": "Arrange urgent repair"
}
'@ | Set-Content -Encoding utf8 README.md