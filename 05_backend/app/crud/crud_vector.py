from typing import List, Optional
from app.core.vector_store import VectorStore
from app.core.config import settings
from qdrant_client import models

class VectorRepository:
    def __init__(self):
        vector_store=VectorStore()
        self.vector_client=vector_store.client

    async def search_vector_by_user_id(self,user_id:str) -> Optional[List[float]]:
        """
        根據user_id搜尋對應的使用者向量。
        Args:
            user_id:使用者ID。

        Returns:
            如果找到，則回傳使用者向量(List[float])；否則回傳None。
        """
        try:
            records, _=self.vector_client.scroll(
                collection_name=settings.COLLECTION_NAME_USER_HISTORY,
                scroll_filter=models.Filter(
                    must=[
                        models.FieldCondition(
                            key="original_id",
                            match=models.MatchValue(value=user_id),
                            ),
                    ]
                ),
                limit=1,with_vectors=True
            )

            if not records:
                print(f"找不到user_id'{user_id}'的向量。")
                return None
            
            user_vector=records[0].vector
            if user_vector is None:
                return None
            
            if isinstance(user_vector, list):
                result: List[float] = []

                for v in user_vector:
                    if not isinstance(v, (int, float)):
                        raise TypeError("使用者向量包含非數值資料。")
                
                    result.append(float(v))

                return result
            
            raise TypeError("使用者向量格式不正確。")

        except Exception as e:
            print(f"搜尋user_id'{user_id}'的向量時發生錯誤:{e}")
            raise

    async def search_similar_users(self,query_vector:List[float],limit:int):
        """
        根據輸入的查詢向量(query_vector)在向量資料庫中搜尋相似的使用者。
        Args:
            query_vector(float):查詢的向量，通常代表某個使用者的特徵表示。
            limit(int):要返回的相似使用者數量上限。

        Returns:
            向量搜尋結果，包含相似使用者的資料與其相似度。
        """

        try:
            results = self.vector_client.query_points(
                collection_name=settings.COLLECTION_NAME_USER_HISTORY,
                query=query_vector,
                limit=limit,
                with_payload=True
            )
            return results.points
        except Exception as e:
            print(f"搜尋相似用戶的向量時發生錯誤:{e}")
            raise
    async def cleanup(self):
        self.vector_client.close()