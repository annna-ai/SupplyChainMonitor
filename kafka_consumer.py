from kafka import KafkaProducer, KafkaConsumer
from analyzer import analyze_news
import json

producer = KafkaProducer(
    bootstrap_servers='127.0.0.1:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
    request_timeout_ms=10000,
    max_block_ms=10000
)


def send_news(company: str, headline: str, source: str):
    producer.send('supply-chain-news', {
        'company': company,
        'headline': headline,
        'source': source
    })
    producer.flush()
    print(f"Sent news for {company}: {headline}")


def start_consumer():
    consumer = KafkaConsumer(
        'supply-chain-news',
        bootstrap_servers='127.0.0.1:9092',
        value_deserializer=lambda v: json.loads(v.decode('utf-8')),
        auto_offset_reset='latest',
        group_id='supply-chain-group3'
    )
    print("Listening for news...")
    for message in consumer:
        data = message.value
        print(f"Received news for {data['company']}: {data['headline']}")

        # Send to AI analyzer
        analyze_news(data['company'], data['headline'])


if __name__ == '__main__':
    start_consumer()
