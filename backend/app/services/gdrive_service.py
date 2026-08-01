import os
import json
import uuid
from typing import Dict, Any, Optional
from fastapi import UploadFile
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload
import io

from app.config.settings import settings
from app.core.logging import logger

LOCAL_RECEIPTS_DIR = os.path.join(os.getcwd(), "uploads", "receipts")
os.makedirs(LOCAL_RECEIPTS_DIR, exist_ok=True)

class GoogleDriveService:
    def __init__(self):
        self.service = None
        self.folder_id = settings.GOOGLE_DRIVE_FOLDER_ID
        self._init_drive_client()

    def _init_drive_client(self):
        if settings.GOOGLE_SERVICE_ACCOUNT_JSON:
            try:
                creds_dict = json.loads(settings.GOOGLE_SERVICE_ACCOUNT_JSON)
                creds = Credentials.from_service_account_info(
                    creds_dict,
                    scopes=["https://www.googleapis.com/auth/drive.file"]
                )
                self.service = build("drive", "v3", credentials=creds)
                logger.info("Google Drive service initialized successfully.")
                
                # Check or create "Expense Tracker" folder if folder_id not set
                if not self.folder_id:
                    self.folder_id = self._get_or_create_folder("Expense Tracker")
            except Exception as e:
                logger.warning(f"Could not initialize Google Drive client: {e}. Falling back to local storage.")
                self.service = None

    def _get_or_create_folder(self, folder_name: str) -> str:
        if not self.service:
            return ""
        try:
            query = f"name = '{folder_name}' and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
            results = self.service.files().list(q=query, fields="files(id, name)").execute()
            items = results.get("files", [])
            if items:
                return items[0]["id"]
            
            # Create folder
            file_metadata = {
                "name": folder_name,
                "mimeType": "application/vnd.google-apps.folder"
            }
            folder = self.service.files().create(body=file_metadata, fields="id").execute()
            logger.info(f"Created Google Drive folder '{folder_name}' with ID: {folder['id']}")
            return folder["id"]
        except Exception as e:
            logger.error(f"Error creating Google Drive folder: {e}")
            return ""

    async def upload_file(self, file: UploadFile) -> Dict[str, str]:
        file_bytes = await file.read()
        file_name = file.filename or f"receipt_{uuid.uuid4().hex[:8]}.png"
        content_type = file.content_type or "application/octet-stream"

        if self.service:
            try:
                file_metadata = {"name": file_name}
                if self.folder_id:
                    file_metadata["parents"] = [self.folder_id]

                media = MediaIoBaseUpload(
                    io.BytesIO(file_bytes),
                    mimetype=content_type,
                    resumable=True
                )
                
                gfile = self.service.files().create(
                    body=file_metadata,
                    media_body=media,
                    fields="id, webViewLink, webContentLink"
                ).execute()

                file_id = gfile.get("id")
                # Make publicly viewable if possible
                try:
                    self.service.permissions().create(
                        fileId=file_id,
                        body={"role": "reader", "type": "anyone"}
                    ).execute()
                except Exception:
                    pass

                view_link = gfile.get("webViewLink", f"/api/v1/files/{file_id}")
                download_link = gfile.get("webContentLink", f"/api/v1/files/download/{file_id}")

                return {
                    "receipt_file_id": file_id,
                    "receipt_name": file_name,
                    "receipt_view_link": view_link,
                    "receipt_download_link": download_link
                }
            except Exception as e:
                logger.error(f"Google Drive upload failed: {e}. Storing locally.")

        # Local Fallback
        unique_name = f"{uuid.uuid4().hex}_{file_name}"
        local_path = os.path.join(LOCAL_RECEIPTS_DIR, unique_name)
        with open(local_path, "wb") as f:
            f.write(file_bytes)

        return {
            "receipt_file_id": unique_name,
            "receipt_name": file_name,
            "receipt_view_link": f"/api/v1/files/preview/{unique_name}",
            "receipt_download_link": f"/api/v1/files/download/{unique_name}"
        }

    async def delete_file(self, file_id: str) -> bool:
        if self.service:
            try:
                self.service.files().delete(fileId=file_id).execute()
                logger.info(f"Deleted file {file_id} from Google Drive")
                return True
            except Exception as e:
                logger.warning(f"Could not delete Google Drive file {file_id}: {e}")

        # Local Fallback check
        local_path = os.path.join(LOCAL_RECEIPTS_DIR, file_id)
        if os.path.exists(local_path):
            try:
                os.remove(local_path)
                return True
            except Exception:
                pass
        return False

gdrive_service = GoogleDriveService()
