import boto3
import json
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

s3 = boto3.client(
    's3',
    aws_access_key_id=os.environ.get('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.environ.get('AWS_SECRET_ACCESS_KEY'),
    region_name='us-east-1'
)

BUCKET_NAME = os.environ.get('AWS_BUCKET_NAME', 'supply-chain-monitor-reports')

def save_report_to_s3(company: str, alerts: list):
    report = {
        'company': company,
        'generated_at': str(datetime.now()),
        'total_alerts': len(alerts),
        'alerts': alerts
    }
    
    filename = f"reports/{company}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=filename,
        Body=json.dumps(report),
        ContentType='application/json'
    )
    
    print(f"Report saved to S3: {filename}")
    return filename

def get_reports_from_s3(company: str = None):
    prefix = f"reports/{company}_" if company else "reports/"
    
    response = s3.list_objects_v2(
        Bucket=BUCKET_NAME,
        Prefix=prefix
    )
    
    reports = []
    if 'Contents' in response:
        for obj in response['Contents']:
            reports.append({
                'filename': obj['Key'],
                'size': obj['Size'],
                'last_modified': str(obj['LastModified'])
            })
    
    return reports
