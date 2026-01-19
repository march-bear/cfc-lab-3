from random import randint

import paho.mqtt.client as mqtt
import time
import json
import socket
import sys

BROKER_HOST = "cloud"
BROKER_PORT = 1883
TOPIC = "cfc/lab-3/sensor"


def publish_temp(client: mqtt.Client, topic, payload, hostname, port):
    try:
        result = client.publish(topic, payload, qos=1, retain=False)
        result.wait_for_publish()
        print(f"Published '{payload}' to topic '{topic}'; mid {result.mid}", flush=True)
    except Exception as e:
        print(e)

if __name__ == '__main__':
    try:
        socket.gethostbyname(BROKER_HOST)
        print(f"Host {BROKER_HOST} is resolvable")
    except socket.gaierror:
        print(f"Cannot resolve hostname: {BROKER_HOST}")
        print("Trying IP address instead...")
        sys.exit(2)
    
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="edge-temp-sensor", protocol=mqtt.MQTTv311)

    latest = time.time_ns()
    while True:
        if time.time_ns() - latest < 1_000_000_000:
            continue
        latest = time.time_ns()
        try:
            print("Trying connect...", flush=True)
            client.connect(BROKER_HOST, BROKER_PORT, 60)
            print("Success", flush=True)
            break
        except ConnectionRefusedError:
            pass
        
    client.loop_start()

    latest = time.time_ns()
    while True:
        try:
            if time.time_ns() - latest < 1_000_000_000:
                continue

            latest = time.time_ns()

            data = {
                "temp": randint(0, 100),
                "timestamp": time.ctime()
            }

            payload_json = json.dumps(data)
            
            publish_temp(client, TOPIC, payload_json, BROKER_HOST, BROKER_PORT)
        except KeyboardInterrupt:
            break
    
    client.loop_stop()
    client.disconnect()
