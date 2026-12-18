import json

def lambda_handler(event, context):

    student = {
        "name": "Student",
        "course": "Python Programming",
        "project": "Serverless Python on AWS",
        "status": "Successfully Completed"
    }

    return {
        "statusCode": 200,
        "body": json.dumps(student)
    }