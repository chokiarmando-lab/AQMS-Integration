
from app.integrations.ai2 import AI2Client

client = AI2Client()

try:
    result = client.health_check()

    print("AI 2 CONNECTION SUCCESS")
    print("Response:")
    print(result)

except Exception as error:
    print("AI 2 CONNECTION FAILED")
    print(error)
