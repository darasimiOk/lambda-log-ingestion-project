import json
import logging
import datetime

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    log_data = {
        "timestamp": current_time,
        "message": "Log ingestion function executed successfully",
        "event_received": event,
        "status": "SUCCESS"
    }
    
    logger.info(f"Log entry created: {json.dumps(log_data)}")
    
    return {
        'statusCode': 200,
        'body': json.dumps(log_data)
    }
