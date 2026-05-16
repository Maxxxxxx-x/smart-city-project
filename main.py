import paho.mqtt.client as mqtt
import base64
import csv
import os

from datetime import datetime
from report import Report

address = "broker.hivemq.com"
port = 8000

client_id = f"proto_server-772402c84b474d0477a6f4c8dfc45514995c60e9f224a4875bc3efe4cc34c881"

to_client = "c88a48002ce19551f8562f6e59512e6bd5bbcf464801cf26ed955572e38d1693"
to_server = "119cb4ba0f3ad6c7ee8007f598381f339d2db2b44d998f9c78faa1cdb83c9e5d"

FILE_PATH = "saved_reports.csv"


def init_csv():
    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["timestamp", "client_id", "longitude",
                            "latitude", "description", "image_base64"])


def save_to_csv(timestamp: str, report: Report):
    lon, lat = report.coordinate
    image = base64.b64encode(report.image).decode("utf-8")

    with open(FILE_PATH, mode="a", newline="", encoding="utf-8")as file:
        writer = csv.writer(file)
        writer.writerow([timestamp, report.client_id, lon,
                        lat, report.description, image])


def on_connect(client, userdata, flags, rc, properties):
    print("Connected")
    return


def on_message(client, userdata, msg):
    print("Received report")
    try:
        report = Report.from_json(msg.payload.decode("utf-8"))
        timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")
        print("New report received!")
        print(f"Timestamp: {timestamp}")
        print(report)
        save_to_csv(timestamp, report)
    except Exception as e:
        print(f"Failed to parse report: {e}")
    return


init_csv()
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2,
                     client_id=client_id, transport="websockets")
client.on_message = on_message
client.on_connect = on_connect

client.connect(address, port, 60)
client.subscribe(to_server, 0)
client.loop_forever()
