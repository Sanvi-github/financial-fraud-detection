from kafka import KafkaConsumer
import json
import joblib

model = joblib.load("models/supervised.pkl")

consumer = KafkaConsumer(
    'transaction_stream',
    bootstrap_servers=['localhost:9092'],
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

for msg in consumer:
    txn = msg.value
    pred = model.predict([[txn['amount'], txn['hour']]])

    if pred[0] == 1:
        print("Fraud detected:", txn)