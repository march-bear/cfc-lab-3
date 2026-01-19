FROM python:3.14.2

WORKDIR /home/sensor

RUN pip install paho-mqtt

COPY main.py .

CMD ["python3", "main.py"]
