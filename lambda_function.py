import json
import boto3
from PIL import Image
import urllib.parse

s3 = boto3.client('s3')

def lambda_handler(event, context):

    bucket = event['Records'][0]['s3']['bucket']['name']
    key = urllib.parse.unquote_plus(event['Records'][0]['s3']['object']['key'])

    if key.startswith("resized-"):
        return

    download_path = '/tmp/' + key.split('/')[-1]
    upload_path = '/tmp/resized-' + key.split('/')[-1]

    s3.download_file(bucket, key, download_path)

    with Image.open(download_path) as image:
        image = image.resize((300, 300))
        image.save(upload_path)

    s3.upload_file(upload_path, 'image-output-bucket-21', 'resized/resized-' + key)

    return {
        'statusCode': 200,
        'body': json.dumps('Image resized successfully')
    }
