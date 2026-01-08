from pymilvus import (
    connections,
    FieldSchema,
    CollectionSchema,
    DataType,
    Collection,
    utility,
)
from pymilvus.exceptions import MilvusException
import time

COLLECTION_NAME = "product_embeddings"
EMBEDDING_DIM = 384


def connect_milvus(
    host: str = "localhost",
    port: str = "19530",
    retries: int = 10,
    delay: int = 2,
):
    for attempt in range(retries):
        try:
            connections.connect(
                alias="default",
                host=host,
                port=port,
            )
            print("✅ Connected to Milvus")
            return
        except MilvusException:
            print(f"⏳ Milvus not ready (attempt {attempt + 1}/{retries})")
            time.sleep(delay)

    raise RuntimeError("❌ Could not connect to Milvus")


def get_collection() -> Collection:
    if not utility.has_collection(COLLECTION_NAME):
        fields = [
            FieldSchema(
                name="product_id",
                dtype=DataType.VARCHAR,
                is_primary=True,
                max_length=36,
            ),
            FieldSchema(
                name="embedding",
                dtype=DataType.FLOAT_VECTOR,
                dim=EMBEDDING_DIM,
            ),
        ]

        schema = CollectionSchema(
            fields,
            description="Product embeddings",
        )

        collection = Collection(
            name=COLLECTION_NAME,
            schema=schema,
        )

        collection.create_index(
            field_name="embedding",
            index_params={
                "index_type": "IVF_FLAT",
                "metric_type": "COSINE",
                "params": {"nlist": 128},
            },
        )
    else:
        collection = Collection(COLLECTION_NAME)

    collection.load()
    return collection
