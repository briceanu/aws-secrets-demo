from fastapi import FastAPI
from aws_secrets import get_secret
from logger import logger


app = FastAPI(
    version='0.0.1',
    description='A simple FastAPI app that retrieves and displays secrets from AWS Secrets Manager.'
)
# Load secrets from aws
secrets = get_secret()


@app.get('/secrets-info', summary="Fetch user-related secrets", tags=["Secrets"])
async def fetch_user_secrets():
    """
    Retrieve secrets from AWS Secrets Manager and return selected values.

    This endpoint fetches the 'my_secret' and 'age' fields from the stored secret
    and logs them using the application logger. Useful for testing AWS Secrets integration.
    """
    logger.info("Retrieved secrets: %s", secrets)
    return f"User age: {secrets['age']}, Secret value: {secrets['my_secret']}"
