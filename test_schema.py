
from schema import ComplaintOutput

data = {
    "equipment": "MRI machine",
    "urgency": "high",
    "hospital": "City Hospital",
    "next_action": "Arrange urgent repair"
}

result = ComplaintOutput(**data)

print(result.model_dump_json(indent=2))
