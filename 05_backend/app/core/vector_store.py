from qdrant_client import QdrantClient
from app.core.config import settings


class VectorStore:
    """
    Qdrant 向量資料庫連接管理類別。
    """

    def __init__(self):
        self.client = QdrantClient(
            url=settings.VECTOR_DATABASE_URL,
            api_key=settings.VECTOR_DATABASE_API_KEY,
            prefer_grpc=False,
            timeout=30
        )

    async def close(self):
        """
        關閉 Qdrant 客戶端連線。
        """
        if self.client:
            self.client.close()