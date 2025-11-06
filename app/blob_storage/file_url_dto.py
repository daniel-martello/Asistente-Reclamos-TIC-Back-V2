class FileUrlDto:
    def __init__(self, gpt_storage_id: str, upload_url: str):
        self.gpt_storage_id = gpt_storage_id
        self.upload_url = upload_url
    def to_dict(self):
        return {'gpt_storage_id': self.gpt_storage_id, 'upload_url': self.upload_url}