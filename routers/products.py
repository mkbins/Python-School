from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/products", tags=["products"])


class Product(BaseModel):
    product_id: int
    name: str
    price: int | float
    in_stock: bool


products_list: list = [
    Product(product_id=1, name="Product 1", price=10, in_stock=True),
    Product(product_id=2, name="Product 2", price=17.99, in_stock=False),
    Product(product_id=3, name="Product 3", price=24.59, in_stock=True),
]


@router.get("/")
async def get_products():
    return products_list


@router.get("/{product_id}", status_code=202)
def get_product_by_id(product_id: int):
    product = list(filter(lambda p: p.product_id == product_id, products_list))
    if len(product) == 0:
        raise HTTPException(status_code=404, detail="Product not found!")
    return product[0]
