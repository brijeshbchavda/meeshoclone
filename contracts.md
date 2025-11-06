# Meesho Clone - Frontend & Backend Integration Contracts

## Current Status
✅ **Frontend Complete** - Full e-commerce interface built with:
- Homepage with product listings, banners, categories
- Product detail pages with size/color selection
- Shopping cart with quantity management
- User authentication (login/signup)
- Checkout flow with address management
- User profile with order history
- Category browsing and search functionality
- All UI using mock data from `/app/frontend/src/mockData.js`

## Mock Data Currently Used

### 1. Products (`mockData.js`)
- 50 products across 9 categories
- Properties: name, price, discount, rating, images, sizes, colors, description
- Stored in frontend localStorage

### 2. User Data
- Stored in `localStorage.meesho_user`
- Contains: id, name, email, phone

### 3. Cart Data
- Stored in `localStorage.meesho_cart`
- Array of cart items with product details, quantity, size, color

### 4. Orders
- Stored in `localStorage.meesho_orders`
- Contains order items, address, payment method, total

### 5. Addresses
- Stored in `localStorage.meesho_addresses`
- User's saved delivery addresses

## Backend API Contracts

### Authentication APIs

#### POST /api/auth/signup
```json
Request:
{
  "name": "string",
  "email": "string",
  "phone": "string",
  "password": "string"
}

Response:
{
  "success": true,
  "user": {
    "id": "string",
    "name": "string",
    "email": "string",
    "phone": "string"
  },
  "token": "string"
}
```

#### POST /api/auth/login
```json
Request:
{
  "email": "string",
  "password": "string"
}

Response:
{
  "success": true,
  "user": { "id", "name", "email", "phone" },
  "token": "string"
}
```

#### GET /api/auth/me
```json
Headers: { Authorization: Bearer <token> }
Response:
{
  "success": true,
  "user": { "id", "name", "email", "phone" }
}
```

### Product APIs

#### GET /api/products
Query params: ?category={id}&search={query}&sort={field}&limit={num}&page={num}
```json
Response:
{
  "success": true,
  "products": [ {...product objects...} ],
  "total": number,
  "page": number,
  "totalPages": number
}
```

#### GET /api/products/:id
```json
Response:
{
  "success": true,
  "product": { ...full product details... }
}
```

#### GET /api/categories
```json
Response:
{
  "success": true,
  "categories": [
    { "id", "name", "icon", "image" }
  ]
}
```

### Cart APIs

#### GET /api/cart
```json
Headers: { Authorization: Bearer <token> }
Response:
{
  "success": true,
  "cart": [
    {
      "id": "cart_item_id",
      "productId": "string",
      "product": { ...product details... },
      "quantity": number,
      "size": "string",
      "color": "string"
    }
  ]
}
```

#### POST /api/cart/add
```json
Request:
{
  "productId": "string",
  "quantity": number,
  "size": "string",
  "color": "string"
}

Response:
{
  "success": true,
  "cart": [ ...updated cart items... ]
}
```

#### PUT /api/cart/:itemId
```json
Request:
{
  "quantity": number
}

Response:
{
  "success": true,
  "cart": [ ...updated cart... ]
}
```

#### DELETE /api/cart/:itemId
```json
Response:
{
  "success": true,
  "cart": [ ...updated cart... ]
}
```

### Order APIs

#### POST /api/orders
```json
Request:
{
  "items": [ array of cart items ],
  "addressId": "string",
  "paymentMethod": "cod" | "online"
}

Response:
{
  "success": true,
  "order": {
    "id": "string",
    "items": [],
    "address": {},
    "paymentMethod": "string",
    "total": number,
    "status": "Placed",
    "createdAt": "date"
  }
}
```

#### GET /api/orders
```json
Headers: { Authorization: Bearer <token> }
Response:
{
  "success": true,
  "orders": [ ...order objects... ]
}
```

#### GET /api/orders/:id
```json
Response:
{
  "success": true,
  "order": { ...order details... }
}
```

### Address APIs

#### GET /api/addresses
```json
Headers: { Authorization: Bearer <token> }
Response:
{
  "success": true,
  "addresses": [
    {
      "id": "string",
      "name": "string",
      "phone": "string",
      "address": "string",
      "pincode": "string",
      "city": "string",
      "state": "string",
      "isDefault": boolean
    }
  ]
}
```

#### POST /api/addresses
```json
Request:
{
  "name": "string",
  "phone": "string",
  "address": "string",
  "pincode": "string",
  "city": "string",
  "state": "string"
}

Response:
{
  "success": true,
  "address": { ...address object... }
}
```

## MongoDB Collections

### 1. users
```javascript
{
  _id: ObjectId,
  name: String,
  email: String (unique),
  phone: String,
  password: String (hashed),
  createdAt: Date,
  updatedAt: Date
}
```

### 2. products
```javascript
{
  _id: ObjectId,
  name: String,
  price: Number,
  originalPrice: Number,
  discount: Number,
  rating: Number,
  reviews: Number,
  image: String,
  images: [String],
  category: String,
  categoryId: Number,
  freeDelivery: Boolean,
  cashOnDelivery: Boolean,
  sizes: [String],
  colors: [String],
  description: String,
  details: String,
  createdAt: Date,
  updatedAt: Date
}
```

### 3. categories
```javascript
{
  _id: ObjectId,
  id: Number,
  name: String,
  icon: String,
  image: String
}
```

### 4. carts
```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: users),
  items: [
    {
      productId: ObjectId (ref: products),
      quantity: Number,
      size: String,
      color: String
    }
  ],
  updatedAt: Date
}
```

### 5. orders
```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: users),
  items: [
    {
      productId: ObjectId (ref: products),
      product: Object,
      quantity: Number,
      size: String,
      color: String,
      price: Number
    }
  ],
  address: {
    name: String,
    phone: String,
    address: String,
    pincode: String,
    city: String,
    state: String
  },
  paymentMethod: String,
  total: Number,
  status: String,
  createdAt: Date,
  updatedAt: Date
}
```

### 6. addresses
```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: users),
  name: String,
  phone: String,
  address: String,
  pincode: String,
  city: String,
  state: String,
  isDefault: Boolean,
  createdAt: Date
}
```

## Frontend Integration Plan

### Phase 1: Replace Mock Auth
1. Update `/app/frontend/src/pages/Login.jsx` to call `/api/auth/login`
2. Update `/app/frontend/src/pages/Signup.jsx` to call `/api/auth/signup`
3. Store JWT token in localStorage
4. Create axios interceptor for authentication headers

### Phase 2: Replace Mock Products
1. Update `/app/frontend/src/pages/Home.jsx` to fetch from `/api/products`
2. Update `/app/frontend/src/pages/ProductDetail.jsx` to fetch from `/api/products/:id`
3. Update `/app/frontend/src/pages/Category.jsx` to fetch filtered products
4. Update `/app/frontend/src/pages/Search.jsx` to use API search

### Phase 3: Replace Mock Cart
1. Update cart operations to use `/api/cart/*` endpoints
2. Update cart count to fetch from backend
3. Remove localStorage cart logic

### Phase 4: Replace Mock Orders & Addresses
1. Update checkout to use `/api/orders` and `/api/addresses`
2. Update profile page to fetch real order history
3. Remove localStorage order/address logic

## Implementation Notes

- Backend will seed initial product data from mockData.js
- JWT authentication will be used for protected routes
- Password hashing with bcrypt
- All product images already use external URLs (Unsplash)
- Cart persists in database per user
- Orders are immutable once created
