from pydantic import BaseModel, Field, field_validator
from typing import Optional

class BookBase(BaseModel):
    title: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)
    isbn: str = Field(..., min_length=13, max_length=13)
    quantity: int = Field(..., ge=0)

    @field_validator('quantity')
    @classmethod
    def validate_quantity(cls, v):
        if not isinstance(v, int):
            raise ValueError('Quantity must be an integer')
        if v < 0:
            raise ValueError('Quantity must be greater than or equal to 0')
        return v

    @field_validator('isbn')
    @classmethod
    def validate_isbn(cls, v):
        if not v.isdigit():
            raise ValueError('ISBN must contain only digits')
        if len(v) != 13:
            raise ValueError('ISBN must be exactly 13 digits')
        return v


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1)
    author: Optional[str] = Field(None, min_length=1)
    quantity: Optional[int] = Field(None, ge=0)

    @field_validator('quantity')
    @classmethod
    def validate_quantity(cls, v):
        if v is not None:
            if not isinstance(v, int):
                raise ValueError('Quantity must be an integer')
            if v < 0:
                raise ValueError('Quantity must be greater than or equal to 0')
        return v


class BookResponse(BookBase):
    id: str = Field(..., alias="_id")

    class Config:
        populate_by_name = True

