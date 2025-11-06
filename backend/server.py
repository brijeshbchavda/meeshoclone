from fastapi import FastAPI, APIRouter, HTTPException, Depends, status, Query
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import List, Optional, Dict, Any
import uuid
from datetime import datetime, timezone, timedelta
from passlib.context import CryptContext
import jwt
from enum import Enum

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# JWT Configuration
JWT_SECRET = os.environ.get('JWT_SECRET', 'your-secret-key-change-in-production')
JWT_ALGORITHM = "HS256"
JWT_EXPIRATION_HOURS = 24 * 7  # 7 days

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Security
security = HTTPBearer()

# Create the main app
app = FastAPI(title="Meesho Clone API")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# ==================== ENUMS ====================
class UserRole(str, Enum):
    BUYER = "buyer"
    SELLER = "seller"
    ADMIN = "admin"

class OrderStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

# ==================== MODELS ====================

# User Models
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)
    name: str
    phone: Optional[str] = None
    role: UserRole = UserRole.BUYER

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: EmailStr
    name: str
    phone: Optional[str] = None
    role: UserRole
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class UserResponse(BaseModel):
    id: str
    email: str
    name: str
    phone: Optional[str]
    role: str
    created_at: datetime

class UserUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None

# Category Models
class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None
    parent_id: Optional[str] = None
    image: Optional[str] = None

class Category(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: Optional[str] = None
    parent_id: Optional[str] = None
    image: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# Product Models
class ProductCreate(BaseModel):
    name: str
    description: str
    price: float = Field(..., gt=0)
    category_id: str
    images: List[str] = []
    stock: int = Field(default=0, ge=0)
    discount_percentage: Optional[float] = Field(default=0, ge=0, le=100)

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    category_id: Optional[str] = None
    images: Optional[List[str]] = None
    stock: Optional[int] = Field(None, ge=0)
    discount_percentage: Optional[float] = Field(None, ge=0, le=100)

class Product(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    seller_id: str
    name: str
    description: str
    price: float
    category_id: str
    images: List[str]
    stock: int
    discount_percentage: float
    rating: float = 0.0
    review_count: int = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# Address Models
class AddressCreate(BaseModel):
    full_name: str
    phone: str
    address_line1: str
    address_line2: Optional[str] = None
    city: str
    state: str
    pincode: str
    is_default: bool = False

class AddressUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    address_line1: Optional[str] = None
    address_line2: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None

class Address(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    full_name: str
    phone: str
    address_line1: str
    address_line2: Optional[str] = None
    city: str
    state: str
    pincode: str
    is_default: bool = False
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# Cart Models
class CartItemAdd(BaseModel):
    product_id: str
    quantity: int = Field(default=1, gt=0)

class CartItemUpdate(BaseModel):
    quantity: int = Field(..., gt=0)

class CartItem(BaseModel):
    product_id: str
    quantity: int
    added_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Cart(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    items: List[CartItem] = []
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# Order Models
class OrderItemCreate(BaseModel):
    product_id: str
    quantity: int
    price: float

class OrderCreate(BaseModel):
    address_id: str
    items: List[OrderItemCreate]
    payment_method: str = "COD"  # Cash on Delivery for now

class OrderItem(BaseModel):
    product_id: str
    product_name: str
    quantity: int
    price: float
    subtotal: float

class Order(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    order_number: str
    items: List[OrderItem]
    total_amount: float
    status: OrderStatus = OrderStatus.PENDING
    payment_method: str
    shipping_address: Dict[str, Any]
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# Review Models
class ReviewCreate(BaseModel):
    product_id: str
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str] = None

class ReviewUpdate(BaseModel):
    rating: Optional[int] = Field(None, ge=1, le=5)
    comment: Optional[str] = None

class Review(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    product_id: str
    user_id: str
    user_name: str
    rating: int
    comment: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# Wishlist Models
class WishlistItem(BaseModel):
    product_id: str
    added_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Wishlist(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    items: List[WishlistItem] = []
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# ==================== HELPER FUNCTIONS ====================

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(hours=JWT_EXPIRATION_HOURS)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return encoded_jwt

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> User:
    try:
        token = credentials.credentials
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.JWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    
    user_doc = await db.users.find_one({"id": user_id}, {"_id": 0})
    if user_doc is None:
        raise HTTPException(status_code=401, detail="User not found")
    
    if isinstance(user_doc.get('created_at'), str):
        user_doc['created_at'] = datetime.fromisoformat(user_doc['created_at'])
    if isinstance(user_doc.get('updated_at'), str):
        user_doc['updated_at'] = datetime.fromisoformat(user_doc['updated_at'])
    
    return User(**user_doc)

async def get_current_seller(current_user: User = Depends(get_current_user)) -> User:
    if current_user.role not in [UserRole.SELLER, UserRole.ADMIN]:
        raise HTTPException(status_code=403, detail="Not authorized. Seller role required.")
    return current_user

async def get_current_admin(current_user: User = Depends(get_current_user)) -> User:
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Not authorized. Admin role required.")
    return current_user

# ==================== AUTHENTICATION ROUTES ====================

@api_router.post("/auth/register", response_model=dict)
async def register(user_data: UserCreate):
    # Check if user already exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create new user
    hashed_password = hash_password(user_data.password)
    user = User(
        email=user_data.email,
        name=user_data.name,
        phone=user_data.phone,
        role=user_data.role
    )
    
    user_dict = user.model_dump()
    user_dict['password'] = hashed_password
    user_dict['created_at'] = user_dict['created_at'].isoformat()
    user_dict['updated_at'] = user_dict['updated_at'].isoformat()
    
    await db.users.insert_one(user_dict)
    
    # Create access token
    access_token = create_access_token({"sub": user.id, "role": user.role})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserResponse(**user.model_dump())
    }

@api_router.post("/auth/login", response_model=dict)
async def login(credentials: UserLogin):
    user_doc = await db.users.find_one({"email": credentials.email}, {"_id": 0})
    if not user_doc:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    if not verify_password(credentials.password, user_doc['password']):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    # Create access token
    access_token = create_access_token({"sub": user_doc['id'], "role": user_doc['role']})
    
    # Remove password from response
    user_doc.pop('password')
    if isinstance(user_doc.get('created_at'), str):
        user_doc['created_at'] = datetime.fromisoformat(user_doc['created_at'])
    if isinstance(user_doc.get('updated_at'), str):
        user_doc['updated_at'] = datetime.fromisoformat(user_doc['updated_at'])
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserResponse(**user_doc)
    }

# ==================== USER ROUTES ====================

@api_router.get("/users/me", response_model=UserResponse)
async def get_current_user_profile(current_user: User = Depends(get_current_user)):
    return UserResponse(**current_user.model_dump())

@api_router.put("/users/me", response_model=UserResponse)
async def update_user_profile(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user)
):
    update_data = user_update.model_dump(exclude_unset=True)
    if not update_data:
        return UserResponse(**current_user.model_dump())
    
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    await db.users.update_one(
        {"id": current_user.id},
        {"$set": update_data}
    )
    
    updated_user_doc = await db.users.find_one({"id": current_user.id}, {"_id": 0})
    updated_user_doc.pop('password', None)
    
    if isinstance(updated_user_doc.get('created_at'), str):
        updated_user_doc['created_at'] = datetime.fromisoformat(updated_user_doc['created_at'])
    if isinstance(updated_user_doc.get('updated_at'), str):
        updated_user_doc['updated_at'] = datetime.fromisoformat(updated_user_doc['updated_at'])
    
    return UserResponse(**updated_user_doc)

@api_router.get("/users/{user_id}", response_model=UserResponse)
async def get_user_by_id(user_id: str):
    user_doc = await db.users.find_one({"id": user_id}, {"_id": 0, "password": 0})
    if not user_doc:
        raise HTTPException(status_code=404, detail="User not found")
    
    if isinstance(user_doc.get('created_at'), str):
        user_doc['created_at'] = datetime.fromisoformat(user_doc['created_at'])
    if isinstance(user_doc.get('updated_at'), str):
        user_doc['updated_at'] = datetime.fromisoformat(user_doc['updated_at'])
    
    return UserResponse(**user_doc)

# ==================== CATEGORY ROUTES ====================

@api_router.post("/categories", response_model=Category)
async def create_category(
    category_data: CategoryCreate,
    current_user: User = Depends(get_current_admin)
):
    category = Category(**category_data.model_dump())
    category_dict = category.model_dump()
    category_dict['created_at'] = category_dict['created_at'].isoformat()
    
    await db.categories.insert_one(category_dict)
    return category

@api_router.get("/categories", response_model=List[Category])
async def get_categories():
    categories = await db.categories.find({}, {"_id": 0}).to_list(1000)
    for cat in categories:
        if isinstance(cat.get('created_at'), str):
            cat['created_at'] = datetime.fromisoformat(cat['created_at'])
    return categories

@api_router.get("/categories/{category_id}", response_model=Category)
async def get_category_by_id(category_id: str):
    category = await db.categories.find_one({"id": category_id}, {"_id": 0})
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    if isinstance(category.get('created_at'), str):
        category['created_at'] = datetime.fromisoformat(category['created_at'])
    
    return Category(**category)

# ==================== PRODUCT ROUTES ====================

@api_router.post("/products", response_model=Product)
async def create_product(
    product_data: ProductCreate,
    current_user: User = Depends(get_current_seller)
):
    # Verify category exists
    category = await db.categories.find_one({"id": product_data.category_id})
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    product = Product(
        **product_data.model_dump(),
        seller_id=current_user.id
    )
    
    product_dict = product.model_dump()
    product_dict['created_at'] = product_dict['created_at'].isoformat()
    product_dict['updated_at'] = product_dict['updated_at'].isoformat()
    
    await db.products.insert_one(product_dict)
    return product

@api_router.put("/products/{product_id}", response_model=Product)
async def update_product(
    product_id: str,
    product_update: ProductUpdate,
    current_user: User = Depends(get_current_seller)
):
    # Check if product exists and belongs to seller
    product_doc = await db.products.find_one({"id": product_id}, {"_id": 0})
    if not product_doc:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if product_doc['seller_id'] != current_user.id and current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Not authorized to update this product")
    
    update_data = product_update.model_dump(exclude_unset=True)
    if not update_data:
        if isinstance(product_doc.get('created_at'), str):
            product_doc['created_at'] = datetime.fromisoformat(product_doc['created_at'])
        if isinstance(product_doc.get('updated_at'), str):
            product_doc['updated_at'] = datetime.fromisoformat(product_doc['updated_at'])
        return Product(**product_doc)
    
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    await db.products.update_one(
        {"id": product_id},
        {"$set": update_data}
    )
    
    updated_product = await db.products.find_one({"id": product_id}, {"_id": 0})
    if isinstance(updated_product.get('created_at'), str):
        updated_product['created_at'] = datetime.fromisoformat(updated_product['created_at'])
    if isinstance(updated_product.get('updated_at'), str):
        updated_product['updated_at'] = datetime.fromisoformat(updated_product['updated_at'])
    
    return Product(**updated_product)

@api_router.delete("/products/{product_id}")
async def delete_product(
    product_id: str,
    current_user: User = Depends(get_current_seller)
):
    product_doc = await db.products.find_one({"id": product_id})
    if not product_doc:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if product_doc['seller_id'] != current_user.id and current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Not authorized to delete this product")
    
    await db.products.delete_one({"id": product_id})
    return {"message": "Product deleted successfully"}

@api_router.get("/products", response_model=Dict[str, Any])
async def get_products(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    category_id: Optional[str] = None,
    search: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    sort_by: Optional[str] = Query(None, regex="^(price_asc|price_desc|rating|newest)$")
):
    query = {}
    
    if category_id:
        query['category_id'] = category_id
    
    if search:
        query['$or'] = [
            {'name': {'$regex': search, '$options': 'i'}},
            {'description': {'$regex': search, '$options': 'i'}}
        ]
    
    if min_price is not None:
        query['price'] = query.get('price', {})
        query['price']['$gte'] = min_price
    
    if max_price is not None:
        query['price'] = query.get('price', {})
        query['price']['$lte'] = max_price
    
    # Count total
    total = await db.products.count_documents(query)
    
    # Sort
    sort_order = [("created_at", -1)]  # default: newest first
    if sort_by == "price_asc":
        sort_order = [("price", 1)]
    elif sort_by == "price_desc":
        sort_order = [("price", -1)]
    elif sort_by == "rating":
        sort_order = [("rating", -1)]
    
    products = await db.products.find(query, {"_id": 0}).sort(sort_order).skip(skip).limit(limit).to_list(limit)
    
    for product in products:
        if isinstance(product.get('created_at'), str):
            product['created_at'] = datetime.fromisoformat(product['created_at'])
        if isinstance(product.get('updated_at'), str):
            product['updated_at'] = datetime.fromisoformat(product['updated_at'])
    
    return {
        "products": products,
        "total": total,
        "skip": skip,
        "limit": limit
    }

@api_router.get("/products/{product_id}", response_model=Product)
async def get_product_by_id(product_id: str):
    product = await db.products.find_one({"id": product_id}, {"_id": 0})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if isinstance(product.get('created_at'), str):
        product['created_at'] = datetime.fromisoformat(product['created_at'])
    if isinstance(product.get('updated_at'), str):
        product['updated_at'] = datetime.fromisoformat(product['updated_at'])
    
    return Product(**product)

@api_router.get("/products/seller/me", response_model=List[Product])
async def get_my_products(current_user: User = Depends(get_current_seller)):
    products = await db.products.find({"seller_id": current_user.id}, {"_id": 0}).to_list(1000)
    
    for product in products:
        if isinstance(product.get('created_at'), str):
            product['created_at'] = datetime.fromisoformat(product['created_at'])
        if isinstance(product.get('updated_at'), str):
            product['updated_at'] = datetime.fromisoformat(product['updated_at'])
    
    return products

# ==================== ADDRESS ROUTES ====================

@api_router.post("/addresses", response_model=Address)
async def create_address(
    address_data: AddressCreate,
    current_user: User = Depends(get_current_user)
):
    # If this is set as default, unset all other defaults
    if address_data.is_default:
        await db.addresses.update_many(
            {"user_id": current_user.id},
            {"$set": {"is_default": False}}
        )
    
    address = Address(
        **address_data.model_dump(),
        user_id=current_user.id
    )
    
    address_dict = address.model_dump()
    address_dict['created_at'] = address_dict['created_at'].isoformat()
    
    await db.addresses.insert_one(address_dict)
    return address

@api_router.get("/addresses", response_model=List[Address])
async def get_addresses(current_user: User = Depends(get_current_user)):
    addresses = await db.addresses.find({"user_id": current_user.id}, {"_id": 0}).to_list(1000)
    
    for addr in addresses:
        if isinstance(addr.get('created_at'), str):
            addr['created_at'] = datetime.fromisoformat(addr['created_at'])
    
    return addresses

@api_router.get("/addresses/{address_id}", response_model=Address)
async def get_address_by_id(
    address_id: str,
    current_user: User = Depends(get_current_user)
):
    address = await db.addresses.find_one({"id": address_id, "user_id": current_user.id}, {"_id": 0})
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    
    if isinstance(address.get('created_at'), str):
        address['created_at'] = datetime.fromisoformat(address['created_at'])
    
    return Address(**address)

@api_router.put("/addresses/{address_id}", response_model=Address)
async def update_address(
    address_id: str,
    address_update: AddressUpdate,
    current_user: User = Depends(get_current_user)
):
    address_doc = await db.addresses.find_one({"id": address_id, "user_id": current_user.id})
    if not address_doc:
        raise HTTPException(status_code=404, detail="Address not found")
    
    update_data = address_update.model_dump(exclude_unset=True)
    if not update_data:
        if isinstance(address_doc.get('created_at'), str):
            address_doc['created_at'] = datetime.fromisoformat(address_doc['created_at'])
        address_doc.pop('_id', None)
        return Address(**address_doc)
    
    await db.addresses.update_one(
        {"id": address_id},
        {"$set": update_data}
    )
    
    updated_address = await db.addresses.find_one({"id": address_id}, {"_id": 0})
    if isinstance(updated_address.get('created_at'), str):
        updated_address['created_at'] = datetime.fromisoformat(updated_address['created_at'])
    
    return Address(**updated_address)

@api_router.delete("/addresses/{address_id}")
async def delete_address(
    address_id: str,
    current_user: User = Depends(get_current_user)
):
    result = await db.addresses.delete_one({"id": address_id, "user_id": current_user.id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Address not found")
    
    return {"message": "Address deleted successfully"}

@api_router.put("/addresses/{address_id}/default", response_model=Address)
async def set_default_address(
    address_id: str,
    current_user: User = Depends(get_current_user)
):
    address = await db.addresses.find_one({"id": address_id, "user_id": current_user.id})
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    
    # Unset all defaults
    await db.addresses.update_many(
        {"user_id": current_user.id},
        {"$set": {"is_default": False}}
    )
    
    # Set this as default
    await db.addresses.update_one(
        {"id": address_id},
        {"$set": {"is_default": True}}
    )
    
    updated_address = await db.addresses.find_one({"id": address_id}, {"_id": 0})
    if isinstance(updated_address.get('created_at'), str):
        updated_address['created_at'] = datetime.fromisoformat(updated_address['created_at'])
    
    return Address(**updated_address)

# ==================== CART ROUTES ====================

@api_router.post("/cart/add")
async def add_to_cart(
    item: CartItemAdd,
    current_user: User = Depends(get_current_user)
):
    # Verify product exists
    product = await db.products.find_one({"id": item.product_id})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Check stock
    if product['stock'] < item.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    
    # Get or create cart
    cart = await db.carts.find_one({"user_id": current_user.id})
    
    if not cart:
        new_cart = Cart(user_id=current_user.id, items=[])
        cart_dict = new_cart.model_dump()
        cart_dict['updated_at'] = cart_dict['updated_at'].isoformat()
        await db.carts.insert_one(cart_dict)
        cart = cart_dict
    
    # Check if product already in cart
    items = cart.get('items', [])
    product_exists = False
    
    for cart_item in items:
        if cart_item['product_id'] == item.product_id:
            cart_item['quantity'] += item.quantity
            product_exists = True
            break
    
    if not product_exists:
        items.append({
            "product_id": item.product_id,
            "quantity": item.quantity,
            "added_at": datetime.now(timezone.utc).isoformat()
        })
    
    await db.carts.update_one(
        {"user_id": current_user.id},
        {
            "$set": {
                "items": items,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    return {"message": "Item added to cart successfully"}

@api_router.put("/cart/update")
async def update_cart_item(
    product_id: str,
    item_update: CartItemUpdate,
    current_user: User = Depends(get_current_user)
):
    cart = await db.carts.find_one({"user_id": current_user.id})
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    
    # Verify product exists and has stock
    product = await db.products.find_one({"id": product_id})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if product['stock'] < item_update.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    
    items = cart.get('items', [])
    product_found = False
    
    for cart_item in items:
        if cart_item['product_id'] == product_id:
            cart_item['quantity'] = item_update.quantity
            product_found = True
            break
    
    if not product_found:
        raise HTTPException(status_code=404, detail="Product not in cart")
    
    await db.carts.update_one(
        {"user_id": current_user.id},
        {
            "$set": {
                "items": items,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    return {"message": "Cart updated successfully"}

@api_router.delete("/cart/remove/{product_id}")
async def remove_from_cart(
    product_id: str,
    current_user: User = Depends(get_current_user)
):
    cart = await db.carts.find_one({"user_id": current_user.id})
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    
    items = cart.get('items', [])
    items = [item for item in items if item['product_id'] != product_id]
    
    await db.carts.update_one(
        {"user_id": current_user.id},
        {
            "$set": {
                "items": items,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    return {"message": "Item removed from cart"}

@api_router.get("/cart")
async def get_cart(current_user: User = Depends(get_current_user)):
    cart = await db.carts.find_one({"user_id": current_user.id}, {"_id": 0})
    
    if not cart:
        return {
            "items": [],
            "total_items": 0,
            "total_amount": 0
        }
    
    # Get product details for each item
    cart_items = []
    total_amount = 0
    
    for item in cart.get('items', []):
        product = await db.products.find_one({"id": item['product_id']}, {"_id": 0})
        if product:
            item_total = product['price'] * item['quantity']
            if product.get('discount_percentage', 0) > 0:
                item_total = item_total * (1 - product['discount_percentage'] / 100)
            
            cart_items.append({
                "product": product,
                "quantity": item['quantity'],
                "subtotal": round(item_total, 2)
            })
            total_amount += item_total
    
    return {
        "items": cart_items,
        "total_items": len(cart_items),
        "total_amount": round(total_amount, 2)
    }

@api_router.delete("/cart")
async def clear_cart(current_user: User = Depends(get_current_user)):
    await db.carts.update_one(
        {"user_id": current_user.id},
        {
            "$set": {
                "items": [],
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    return {"message": "Cart cleared successfully"}

# ==================== ORDER ROUTES ====================

@api_router.post("/orders", response_model=Order)
async def create_order(
    order_data: OrderCreate,
    current_user: User = Depends(get_current_user)
):
    # Verify address exists
    address = await db.addresses.find_one({"id": order_data.address_id, "user_id": current_user.id}, {"_id": 0})
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    
    # Verify all products and calculate total
    order_items = []
    total_amount = 0
    
    for item in order_data.items:
        product = await db.products.find_one({"id": item.product_id})
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        
        if product['stock'] < item.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for {product['name']}")
        
        # Calculate price with discount
        price = product['price']
        if product.get('discount_percentage', 0) > 0:
            price = price * (1 - product['discount_percentage'] / 100)
        
        subtotal = price * item.quantity
        
        order_items.append(OrderItem(
            product_id=item.product_id,
            product_name=product['name'],
            quantity=item.quantity,
            price=round(price, 2),
            subtotal=round(subtotal, 2)
        ))
        
        total_amount += subtotal
        
        # Update stock
        await db.products.update_one(
            {"id": item.product_id},
            {"$inc": {"stock": -item.quantity}}
        )
    
    # Generate order number
    order_count = await db.orders.count_documents({})
    order_number = f"ORD{str(order_count + 1).zfill(8)}"
    
    # Create order
    order = Order(
        user_id=current_user.id,
        order_number=order_number,
        items=[item.model_dump() for item in order_items],
        total_amount=round(total_amount, 2),
        payment_method=order_data.payment_method,
        shipping_address=address
    )
    
    order_dict = order.model_dump()
    order_dict['created_at'] = order_dict['created_at'].isoformat()
    order_dict['updated_at'] = order_dict['updated_at'].isoformat()
    
    await db.orders.insert_one(order_dict)
    
    # Clear cart
    await db.carts.update_one(
        {"user_id": current_user.id},
        {"$set": {"items": []}}
    )
    
    return order

@api_router.get("/orders", response_model=List[Order])
async def get_orders(current_user: User = Depends(get_current_user)):
    orders = await db.orders.find({"user_id": current_user.id}, {"_id": 0}).sort("created_at", -1).to_list(1000)
    
    for order in orders:
        if isinstance(order.get('created_at'), str):
            order['created_at'] = datetime.fromisoformat(order['created_at'])
        if isinstance(order.get('updated_at'), str):
            order['updated_at'] = datetime.fromisoformat(order['updated_at'])
    
    return orders

@api_router.get("/orders/{order_id}", response_model=Order)
async def get_order_by_id(
    order_id: str,
    current_user: User = Depends(get_current_user)
):
    order = await db.orders.find_one({"id": order_id, "user_id": current_user.id}, {"_id": 0})
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    if isinstance(order.get('created_at'), str):
        order['created_at'] = datetime.fromisoformat(order['created_at'])
    if isinstance(order.get('updated_at'), str):
        order['updated_at'] = datetime.fromisoformat(order['updated_at'])
    
    return Order(**order)

@api_router.put("/orders/{order_id}/status")
async def update_order_status(
    order_id: str,
    status: OrderStatus,
    current_user: User = Depends(get_current_seller)
):
    # Find order and verify seller owns a product in it
    order = await db.orders.find_one({"id": order_id})
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Verify seller owns at least one product in the order
    product_ids = [item['product_id'] for item in order['items']]
    seller_products = await db.products.find(
        {"id": {"$in": product_ids}, "seller_id": current_user.id}
    ).to_list(1000)
    
    if not seller_products and current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Not authorized to update this order")
    
    await db.orders.update_one(
        {"id": order_id},
        {
            "$set": {
                "status": status.value,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    return {"message": "Order status updated successfully"}

@api_router.put("/orders/{order_id}/cancel")
async def cancel_order(
    order_id: str,
    current_user: User = Depends(get_current_user)
):
    order = await db.orders.find_one({"id": order_id, "user_id": current_user.id})
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Can only cancel if not shipped/delivered
    if order['status'] in [OrderStatus.SHIPPED.value, OrderStatus.DELIVERED.value]:
        raise HTTPException(status_code=400, detail="Cannot cancel shipped or delivered order")
    
    # Restore stock
    for item in order['items']:
        await db.products.update_one(
            {"id": item['product_id']},
            {"$inc": {"stock": item['quantity']}}
        )
    
    await db.orders.update_one(
        {"id": order_id},
        {
            "$set": {
                "status": OrderStatus.CANCELLED.value,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    return {"message": "Order cancelled successfully"}

# ==================== REVIEW ROUTES ====================

@api_router.post("/reviews", response_model=Review)
async def create_review(
    review_data: ReviewCreate,
    current_user: User = Depends(get_current_user)
):
    # Verify product exists
    product = await db.products.find_one({"id": review_data.product_id})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Check if user already reviewed this product
    existing_review = await db.reviews.find_one({
        "product_id": review_data.product_id,
        "user_id": current_user.id
    })
    if existing_review:
        raise HTTPException(status_code=400, detail="You have already reviewed this product")
    
    # Create review
    review = Review(
        **review_data.model_dump(),
        user_id=current_user.id,
        user_name=current_user.name
    )
    
    review_dict = review.model_dump()
    review_dict['created_at'] = review_dict['created_at'].isoformat()
    review_dict['updated_at'] = review_dict['updated_at'].isoformat()
    
    await db.reviews.insert_one(review_dict)
    
    # Update product rating
    await update_product_rating(review_data.product_id)
    
    return review

@api_router.get("/reviews/product/{product_id}", response_model=List[Review])
async def get_product_reviews(product_id: str):
    reviews = await db.reviews.find({"product_id": product_id}, {"_id": 0}).sort("created_at", -1).to_list(1000)
    
    for review in reviews:
        if isinstance(review.get('created_at'), str):
            review['created_at'] = datetime.fromisoformat(review['created_at'])
        if isinstance(review.get('updated_at'), str):
            review['updated_at'] = datetime.fromisoformat(review['updated_at'])
    
    return reviews

@api_router.put("/reviews/{review_id}", response_model=Review)
async def update_review(
    review_id: str,
    review_update: ReviewUpdate,
    current_user: User = Depends(get_current_user)
):
    review_doc = await db.reviews.find_one({"id": review_id, "user_id": current_user.id})
    if not review_doc:
        raise HTTPException(status_code=404, detail="Review not found")
    
    update_data = review_update.model_dump(exclude_unset=True)
    if not update_data:
        if isinstance(review_doc.get('created_at'), str):
            review_doc['created_at'] = datetime.fromisoformat(review_doc['created_at'])
        if isinstance(review_doc.get('updated_at'), str):
            review_doc['updated_at'] = datetime.fromisoformat(review_doc['updated_at'])
        review_doc.pop('_id', None)
        return Review(**review_doc)
    
    update_data['updated_at'] = datetime.now(timezone.utc).isoformat()
    
    await db.reviews.update_one(
        {"id": review_id},
        {"$set": update_data}
    )
    
    # Update product rating
    await update_product_rating(review_doc['product_id'])
    
    updated_review = await db.reviews.find_one({"id": review_id}, {"_id": 0})
    if isinstance(updated_review.get('created_at'), str):
        updated_review['created_at'] = datetime.fromisoformat(updated_review['created_at'])
    if isinstance(updated_review.get('updated_at'), str):
        updated_review['updated_at'] = datetime.fromisoformat(updated_review['updated_at'])
    
    return Review(**updated_review)

@api_router.delete("/reviews/{review_id}")
async def delete_review(
    review_id: str,
    current_user: User = Depends(get_current_user)
):
    review = await db.reviews.find_one({"id": review_id, "user_id": current_user.id})
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    
    product_id = review['product_id']
    
    await db.reviews.delete_one({"id": review_id})
    
    # Update product rating
    await update_product_rating(product_id)
    
    return {"message": "Review deleted successfully"}

async def update_product_rating(product_id: str):
    """Helper function to recalculate product rating"""
    reviews = await db.reviews.find({"product_id": product_id}).to_list(1000)
    
    if not reviews:
        await db.products.update_one(
            {"id": product_id},
            {"$set": {"rating": 0.0, "review_count": 0}}
        )
        return
    
    total_rating = sum(review['rating'] for review in reviews)
    avg_rating = total_rating / len(reviews)
    
    await db.products.update_one(
        {"id": product_id},
        {"$set": {"rating": round(avg_rating, 1), "review_count": len(reviews)}}
    )

# ==================== WISHLIST ROUTES ====================

@api_router.post("/wishlist/add")
async def add_to_wishlist(
    product_id: str,
    current_user: User = Depends(get_current_user)
):
    # Verify product exists
    product = await db.products.find_one({"id": product_id})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Get or create wishlist
    wishlist = await db.wishlists.find_one({"user_id": current_user.id})
    
    if not wishlist:
        new_wishlist = Wishlist(user_id=current_user.id, items=[])
        wishlist_dict = new_wishlist.model_dump()
        wishlist_dict['updated_at'] = wishlist_dict['updated_at'].isoformat()
        await db.wishlists.insert_one(wishlist_dict)
        wishlist = wishlist_dict
    
    # Check if product already in wishlist
    items = wishlist.get('items', [])
    
    for item in items:
        if item['product_id'] == product_id:
            raise HTTPException(status_code=400, detail="Product already in wishlist")
    
    items.append({
        "product_id": product_id,
        "added_at": datetime.now(timezone.utc).isoformat()
    })
    
    await db.wishlists.update_one(
        {"user_id": current_user.id},
        {
            "$set": {
                "items": items,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    return {"message": "Product added to wishlist"}

@api_router.delete("/wishlist/remove/{product_id}")
async def remove_from_wishlist(
    product_id: str,
    current_user: User = Depends(get_current_user)
):
    wishlist = await db.wishlists.find_one({"user_id": current_user.id})
    if not wishlist:
        raise HTTPException(status_code=404, detail="Wishlist not found")
    
    items = wishlist.get('items', [])
    items = [item for item in items if item['product_id'] != product_id]
    
    await db.wishlists.update_one(
        {"user_id": current_user.id},
        {
            "$set": {
                "items": items,
                "updated_at": datetime.now(timezone.utc).isoformat()
            }
        }
    )
    
    return {"message": "Product removed from wishlist"}

@api_router.get("/wishlist")
async def get_wishlist(current_user: User = Depends(get_current_user)):
    wishlist = await db.wishlists.find_one({"user_id": current_user.id}, {"_id": 0})
    
    if not wishlist:
        return {"items": []}
    
    # Get product details for each item
    wishlist_items = []
    
    for item in wishlist.get('items', []):
        product = await db.products.find_one({"id": item['product_id']}, {"_id": 0})
        if product:
            if isinstance(product.get('created_at'), str):
                product['created_at'] = datetime.fromisoformat(product['created_at'])
            if isinstance(product.get('updated_at'), str):
                product['updated_at'] = datetime.fromisoformat(product['updated_at'])
            wishlist_items.append({
                "product": product,
                "added_at": item['added_at']
            })
    
    return {"items": wishlist_items}

# ==================== ROOT ROUTE ====================

@api_router.get("/")
async def root():
    return {"message": "Meesho Clone API", "version": "1.0"}

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
