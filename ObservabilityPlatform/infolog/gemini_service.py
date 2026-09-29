import json
import os

from google import genai
from google.genai import types


def explain_error_logs(error_logs):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured.")

    client = genai.Client(
        api_key=api_key
    )

    logs_text = json.dumps(
        error_logs,
        indent=2,
        default=str
    )

    prompt = f"""
You are a backend production debugging assistant.

Analyze the following application error logs.

Do not invent facts that are not present in the logs.
Use the available trace information, service name, endpoint,
status code, error type, and error message.

Application error logs:

{logs_text}

Explain the error, list possible causes, and provide practical
debugging steps.
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=(
                "Return only valid JSON. "
                "Analyze application errors clearly and practically."
            ),
            response_mime_type="application/json",
            response_schema={
                "type": "OBJECT",
                "properties": {
                    "error_explanation": {
                        "type": "STRING"
                    },
                    "possible_causes": {
                        "type": "ARRAY",
                        "items": {
                            "type": "STRING"
                        }
                    },
                    "suggested_debugging_steps": {
                        "type": "ARRAY",
                        "items": {
                            "type": "STRING"
                        }
                    }
                },
                "required": [
                    "error_explanation",
                    "possible_causes",
                    "suggested_debugging_steps"
                ]
            }
        )
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return json.loads(response.text)