# import paho.mqtt.client as mqtt
# import uuid
# import json
# import os

# BROKER_IP = "127.0.0.1"

# # Get or Create Device ID
# if not os.path.exists("device_id.txt"):
#     device_id = str(uuid.uuid4())
#     with open("device_id.txt", "w") as f:
#         f.write(device_id)
# else:
#     with open("device_id.txt", "r") as f:
#         device_id = f.read()

# client = mqtt.Client()
# client.connect(BROKER_IP, 1883)

# # SEND REGISTER MESSAGE
# payload = {
#     "device_id": device_id,
#     "status": "online"
# }

# client.publish("tv/register", json.dumps(payload))

# client.loop_start()