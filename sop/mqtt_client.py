import os
import sys

sys.path.append("/home/taxinq/sop_django")

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")

import django
django.setup()

import json
import paho.mqtt.client as mqtt
from sop.models import StatusTV, DisplayTV
from django.utils import timezone


import socket
import json

hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
BROKER = ip_address
PORT = 1883
USERNAME = "tvuser"
PASSWORD = "tvuser@100"


def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT Broker")
    client.subscribe("tv/+/status")


def on_message(client, userdata, msg):
    try:
        topic_parts = msg.topic.split("/")
        tv_id = topic_parts[1]

        payload = msg.payload.decode()

        print("Message received:", tv_id, payload)

        tv = DisplayTV.objects.get(id=tv_id)

        StatusTV.objects.update_or_create(
            tvid=tv,
            defaults={"status": payload}
        )

    except Exception as e:
        print("Error:", e)


client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)

client.loop_forever()
