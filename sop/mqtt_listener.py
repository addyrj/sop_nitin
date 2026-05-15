import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")

import django
django.setup()

from sop.models import DisplayTV, StatusTV, ProductionLineTV
from django.utils import timezone

import json
import paho.mqtt.client as mqtt

BROKER = "192.168.1.3"
PORT = 1883
USERNAME = "tvuser"
PASSWORD = "tvuser@100"


def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT Broker")

        # subscribe both topics
        client.subscribe("tv/+/completed")
        client.subscribe("tv/+/status")

    else:
        print("Connection failed")



def on_message(client, userdata, msg):
    print(msg.topic)
    topic = msg.topic
    payload = msg.payload.decode()

    try:

        # ---------- TV ONLINE / OFFLINE ----------
        if "status" in topic:

            topic = msg.topic
            payload = msg.payload.decode()

            tv_id = topic.split("/")[1]

            print(f"TV {tv_id} → {payload}")
    

            StatusTV.objects.update_or_create(
                tvid_id=tv_id,
                defaults={
                    "status": payload,
                    "updated_time": timezone.now()
                }
            )


        # ---------- DOWNLOAD COMPLETED ----------
        elif "completed" in topic:
            # TV ID from topic
            tv_id = int(topic.split("/")[1])
            status = payload.strip('"')  # TV se "completed" aa raha hai
        
            tv = DisplayTV.objects.filter(id=tv_id).first()
            if not tv:
                print(f"TV {tv_id} not present in database")
                return
        
            # Get latest ProductionLineTV assigned to this TV
            current_tv_line = ProductionLineTV.objects.filter(display_tv=tv).order_by('-id').first()
            if not current_tv_line:
                print(f"No production line found for TV {tv.display_number}")
                return
        
            # Update current TV status to completed
            current_tv_line.status = "completed"
            current_tv_line.save()
            print(f"Download completed for TV {tv.display_number}")
        
            # --------- Start Next TV ---------
            next_tv_line = ProductionLineTV.objects.filter(
                production_line=current_tv_line.production_line,
                status="pending"
            ).order_by('id').first()
        
            if not next_tv_line:
                print("All TVs completed for this production line ✅")
                return
        
            # Get media files assigned to next TV
            media_files = MediaFile.objects.filter(
                media_content__production_line=current_tv_line.production_line,
                media_content__display_tv=next_tv_line.display_tv
            )
        
            files_list = [str(f.file) for f in media_files]
        
            # Prepare payload exactly like publishs()
            payload = json.dumps({
                "tvid": next_tv_line.display_tv.id,
                "production_id": current_tv_line.production_line.id,
                "downloadable": True,
                "files": files_list
            })
        
            # Publish to MQTT topic
            topic = f"tv/{next_tv_line.display_tv.id}/command"
            client.publish(topic, payload, retain=True)
        

        else:
            print("NOt found")





    except Exception as e:
        print("Error:", e)
client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)

client.loop_forever()
