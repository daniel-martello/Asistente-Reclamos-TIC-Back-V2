import os
from datetime import datetime, timedelta, UTC
from azure.storage.blob import (
    BlobClient,
    generate_blob_sas,
    BlobSasPermissions
)
from fastapi import HTTPException

from app.exceptions import NotFoundException

CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
CONTAINER_NAME=os.getenv("AZURE_STORAGE_CONTAINER_NAME")

def get_upload_sas_url(file_id:str):
    try:
        blob_client = BlobClient.from_connection_string(
            conn_str=CONNECTION_STRING,
            container_name=CONTAINER_NAME,
            blob_name=file_id
        )

        account_name = blob_client.account_name
        account_key = blob_client.credential.account_key

        permissions = BlobSasPermissions(write=True, create=True)
        expiry_time = datetime.now(UTC) + timedelta(minutes=15)

        sas_token = generate_blob_sas(
            account_name=account_name,
            container_name=CONTAINER_NAME,
            blob_name=file_id,
            account_key=account_key,
            permission=permissions,
            expiry=expiry_time,
        )

        url_with_sas = f"{blob_client.url}?{sas_token}"
        return url_with_sas
    except Exception as e:
        return None

def get_read_sas_url(file_id:str):
    try:
        blob_client = BlobClient.from_connection_string(
            conn_str=CONNECTION_STRING,
            container_name=CONTAINER_NAME,
            blob_name=file_id
        )
        account_name = blob_client.account_name

        sas_token = generate_blob_sas(
            account_name=account_name,
            container_name=CONTAINER_NAME,
            blob_name=file_id,
            account_key=blob_client.credential.account_key,
            permission=BlobSasPermissions(read=True),
            expiry=datetime.now(UTC) + timedelta(hours=8)
        )
        url_with_sas = f"https://{account_name}.blob.core.windows.net/{CONTAINER_NAME}/{file_id}?{sas_token}"
        return url_with_sas
    except Exception as e:
        return None


def delete_file_from_container(file_id:str):
    try:
        blob_client = BlobClient.from_connection_string(
            conn_str=CONNECTION_STRING,
            container_name=CONTAINER_NAME,
            blob_name=file_id
        )
        blob_client.delete_blob()
        return True
    except Exception as e:
        raise NotFoundException('Archivo no encontrado')
