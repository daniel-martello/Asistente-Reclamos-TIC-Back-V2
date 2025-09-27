from auth0_api_python import ApiClient, ApiClientOptions
import os

api_client = ApiClient(ApiClientOptions(
    domain=f"{os.getenv('AUTH0_DOMAIN')}",
    audience=f"{os.getenv('AUTH0_AUDIENCE')}",
))