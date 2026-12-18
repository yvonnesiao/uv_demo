from qdrant_client import QdrantClient
from app.core.config import settings
class VectorStore:
    """
    Qdrant向量資料庫連接管理類別。
    """
    def __init__(self) :
        self.client=QdrantClient(url=settings.VECTOR_DATABASE_URL,)
    async def close(self):
        """
        異步關閉Qdrant客戶端連線。
        """
        if self.client:
            self.client.close()
