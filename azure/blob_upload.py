"""azure/blob_upload.py
Uploads a local dataset to Azure Blob Storage. Configure your connection string before running.
"""
from azure.storage.blob import BlobServiceClient, ContentSettings
import os

def upload_file_to_blob(connection_string, container_name, local_path, blob_name):
    client = BlobServiceClient.from_connection_string(connection_string)
    try:
        container = client.get_container_client(container_name)
        if not container.exists():
            container.create_container()
    except Exception as e:
        # container existence check may vary by SDK version; attempt to create
        pass
    blob_client = client.get_blob_client(container=container_name, blob=blob_name)
    content_settings = ContentSettings(content_type='text/csv')
    with open(local_path, 'rb') as data:
        blob_client.upload_blob(data, overwrite=True, content_settings=content_settings)
    print(f"Uploaded {local_path} to container '{container_name}' as blob '{blob_name}'")

if __name__ == '__main__':
    CONNECTION_STRING = os.getenv('AZURE_STORAGE_CONNECTION_STRING', '<YOUR_AZURE_STORAGE_CONNECTION_STRING>')
    CONTAINER = 'retail-data'
    LOCAL_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'retail_sales_dataset.csv')
    BLOB_NAME = 'retail_sales_dataset.csv'
    upload_file_to_blob(CONNECTION_STRING, CONTAINER, LOCAL_FILE, BLOB_NAME)
