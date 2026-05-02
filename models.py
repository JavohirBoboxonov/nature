from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, DateTime
from .database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=True)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True))
    updated_at = Column(DateTime(timezone=True))

    product = relationship('Product', back_populates='product')
    order = relationship


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    owner = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), 
        unique=True,
        nullable=True,
    )
    title = Column(String, nullable=False)
    price = Column(Integer)

    user = relationship('User', back_populates='user')
    order = relationship('Order', back_populates='order')

class Order(Base):
    id = Column(Integer, primary_key=True, index=True)
    user = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), 
                  unique=True, nullable=False
    )
    product = Column(Integer, ForeignKey('products.id', ondelete='CASCADE'),
                     unique=True, nullable=False
    )

    user = relationship('User', back_populates='user')
    product = relationship('Product', back_populates='product')