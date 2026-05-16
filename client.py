import paho.mqtt.client as mqtt

from report import Report

import random
import time

address = "broker.hivemq.com"
port = 8000

client_id = f"proto_client-772402c84b474d0477a6f4c8dfc45514995c60e9f224a4875bc3efe4cc34c881"

to_client = "c88a48002ce19551f8562f6e59512e6bd5bbcf464801cf26ed955572e38d1693"
to_server = "119cb4ba0f3ad6c7ee8007f598381f339d2db2b44d998f9c78faa1cdb83c9e5d"


def generate_random_report() -> Report:
    random_lon = round(random.uniform(-122.50, -122.35), 5)
    random_lat = round(random.uniform(37.70, 37.81), 5)
    events = [
        "Tree blocks road",
        "Pothole",
        "Road flooded",
        "Road missing",
        "I like apples",
    ]
    random_description = random.choice(events)
    random_image_bytes = bytes(random.getrandbits(8) for _ in range(32))
    return Report(
        client_id=client_id,
        coordinate=(random_lon, random_lat),
        description=random_description,
        image=random_image_bytes,
    )


def on_connect(client, userdata, flags, rc, properties):
    print("Connected to the broker.")
    client.subscribe(to_client, 0)


def on_message(client, userdata, msg):
    message = str(msg.payload, encoding='utf8')
    s = message
    print("\r"+s.rjust(60) + "\nType your message: ", end='')


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2,
                     client_id=client_id, transport="websockets")
client.on_message = on_message
client.on_connect = on_connect
client.connect(address, port, 60)

# Initiate a dedicated thread of execution for network activities
client.loop_start()
time.sleep(.5)
while True:
    time.sleep(0.25)
    report = generate_random_report()
    client.publish(to_server, report.to_json(), 0)

mqttc.loop_stop()
mqttc.disconnect()
print("Connection closed")
