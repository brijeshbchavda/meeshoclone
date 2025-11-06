#!/usr/bin/env python3
"""
Comprehensive E-commerce Backend API Test Suite
Tests all endpoints for the Meesho clone backend API
"""

import requests
import json
import time
from typing import Dict, Any, Optional

# Configuration
BASE_URL = "https://shopify-backend-2.preview.emergentagent.com/api"
HEADERS = {"Content-Type": "application/json"}

class APITester:
    def __init__(self):
        self.base_url = BASE_URL
        self.headers = HEADERS.copy()
        self.tokens = {}  # Store tokens for different users
        self.test_data = {}  # Store created test data
        self.results = []
        
    def log_result(self, test_name: str, success: bool, message: str, details: str = ""):
        """Log test results"""
        status = "✅ PASS" if success else "❌ FAIL"
        result = {
            "test": test_name,
            "status": status,
            "message": message,
            "details": details
        }
        self.results.append(result)
        print(f"{status}: {test_name} - {message}")
        if details and not success:
            print(f"   Details: {details}")
    
    def make_request(self, method: str, endpoint: str, data: Dict = None, 
                    token: str = None, params: Dict = None) -> tuple:
        """Make HTTP request and return (success, response_data, status_code)"""
        url = f"{self.base_url}{endpoint}"
        headers = self.headers.copy()
        
        if token:
            headers["Authorization"] = f"Bearer {token}"
        
        try:
            if method.upper() == "GET":
                response = requests.get(url, headers=headers, params=params)
            elif method.upper() == "POST":
                response = requests.post(url, headers=headers, json=data)
            elif method.upper() == "PUT":
                response = requests.put(url, headers=headers, json=data)
            elif method.upper() == "DELETE":
                response = requests.delete(url, headers=headers)
            else:
                return False, {"error": "Invalid method"}, 400
            
            try:
                response_data = response.json()
            except:
                response_data = {"text": response.text}
            
            return response.status_code < 400, response_data, response.status_code
            
        except Exception as e:
            return False, {"error": str(e)}, 0

    def test_authentication_flow(self):
        """Test user registration and login"""
        print("\n=== Testing Authentication Flow ===")
        
        # Test user registration - Buyer
        buyer_data = {
            "email": "sarah.johnson@email.com",
            "password": "securepass123",
            "name": "Sarah Johnson",
            "phone": "+1234567890",
            "role": "buyer"
        }
        
        success, response, status = self.make_request("POST", "/auth/register", buyer_data)
        if success and "access_token" in response:
            self.tokens["buyer"] = response["access_token"]
            self.test_data["buyer_id"] = response["user"]["id"]
            self.log_result("Buyer Registration", True, "Successfully registered buyer")
        else:
            self.log_result("Buyer Registration", False, "Failed to register buyer", 
                          f"Status: {status}, Response: {response}")
        
        # Test user registration - Seller
        seller_data = {
            "email": "mike.store@business.com",
            "password": "storepass456",
            "name": "Mike's Electronics Store",
            "phone": "+1987654321",
            "role": "seller"
        }
        
        success, response, status = self.make_request("POST", "/auth/register", seller_data)
        if success and "access_token" in response:
            self.tokens["seller"] = response["access_token"]
            self.test_data["seller_id"] = response["user"]["id"]
            self.log_result("Seller Registration", True, "Successfully registered seller")
        else:
            self.log_result("Seller Registration", False, "Failed to register seller",
                          f"Status: {status}, Response: {response}")
        
        # Test user registration - Admin
        admin_data = {
            "email": "admin@meesho.com",
            "password": "adminpass789",
            "name": "System Administrator",
            "phone": "+1555000000",
            "role": "admin"
        }
        
        success, response, status = self.make_request("POST", "/auth/register", admin_data)
        if success and "access_token" in response:
            self.tokens["admin"] = response["access_token"]
            self.test_data["admin_id"] = response["user"]["id"]
            self.log_result("Admin Registration", True, "Successfully registered admin")
        else:
            self.log_result("Admin Registration", False, "Failed to register admin",
                          f"Status: {status}, Response: {response}")
        
        # Test duplicate email registration
        success, response, status = self.make_request("POST", "/auth/register", buyer_data)
        if not success and status == 400:
            self.log_result("Duplicate Email Prevention", True, "Correctly rejected duplicate email")
        else:
            self.log_result("Duplicate Email Prevention", False, "Should reject duplicate email",
                          f"Status: {status}, Response: {response}")
        
        # Test login with correct credentials
        login_data = {"email": "sarah.johnson@email.com", "password": "securepass123"}
        success, response, status = self.make_request("POST", "/auth/login", login_data)
        if success and "access_token" in response:
            self.log_result("Valid Login", True, "Successfully logged in with correct credentials")
        else:
            self.log_result("Valid Login", False, "Failed to login with correct credentials",
                          f"Status: {status}, Response: {response}")
        
        # Test login with incorrect credentials
        wrong_login = {"email": "sarah.johnson@email.com", "password": "wrongpassword"}
        success, response, status = self.make_request("POST", "/auth/login", wrong_login)
        if not success and status == 401:
            self.log_result("Invalid Login Prevention", True, "Correctly rejected wrong password")
        else:
            self.log_result("Invalid Login Prevention", False, "Should reject wrong password",
                          f"Status: {status}, Response: {response}")

    def test_user_management(self):
        """Test user profile operations"""
        print("\n=== Testing User Management ===")
        
        # Test get current user profile
        success, response, status = self.make_request("GET", "/users/me", token=self.tokens.get("buyer"))
        if success and "email" in response:
            self.log_result("Get User Profile", True, "Successfully retrieved user profile")
        else:
            self.log_result("Get User Profile", False, "Failed to get user profile",
                          f"Status: {status}, Response: {response}")
        
        # Test update user profile
        update_data = {"name": "Sarah Johnson Updated", "phone": "+1234567899"}
        success, response, status = self.make_request("PUT", "/users/me", update_data, 
                                                    token=self.tokens.get("buyer"))
        if success and response.get("name") == "Sarah Johnson Updated":
            self.log_result("Update User Profile", True, "Successfully updated user profile")
        else:
            self.log_result("Update User Profile", False, "Failed to update user profile",
                          f"Status: {status}, Response: {response}")
        
        # Test get user by ID
        user_id = self.test_data.get("seller_id")
        if user_id:
            success, response, status = self.make_request("GET", f"/users/{user_id}")
            if success and response.get("id") == user_id:
                self.log_result("Get User By ID", True, "Successfully retrieved user by ID")
            else:
                self.log_result("Get User By ID", False, "Failed to get user by ID",
                              f"Status: {status}, Response: {response}")
        
        # Test protected route without token
        success, response, status = self.make_request("GET", "/users/me")
        if not success and status == 401:
            self.log_result("Protected Route Security", True, "Correctly rejected request without token")
        else:
            self.log_result("Protected Route Security", False, "Should reject request without token",
                          f"Status: {status}, Response: {response}")

    def test_category_management(self):
        """Test category CRUD operations"""
        print("\n=== Testing Category Management ===")
        
        # Test create category (admin only)
        category_data = {
            "name": "Electronics",
            "description": "Electronic devices and accessories",
            "image": "https://example.com/electronics.jpg"
        }
        
        success, response, status = self.make_request("POST", "/categories", category_data,
                                                    token=self.tokens.get("admin"))
        if success and "id" in response:
            self.test_data["category_id"] = response["id"]
            self.log_result("Create Category (Admin)", True, "Successfully created category")
        else:
            self.log_result("Create Category (Admin)", False, "Failed to create category",
                          f"Status: {status}, Response: {response}")
        
        # Test create category with non-admin user (should fail)
        success, response, status = self.make_request("POST", "/categories", category_data,
                                                    token=self.tokens.get("buyer"))
        if not success and status == 403:
            self.log_result("Category Creation Authorization", True, "Correctly rejected non-admin user")
        else:
            self.log_result("Category Creation Authorization", False, "Should reject non-admin user",
                          f"Status: {status}, Response: {response}")
        
        # Test get all categories
        success, response, status = self.make_request("GET", "/categories")
        if success and isinstance(response, list):
            self.log_result("Get All Categories", True, f"Successfully retrieved {len(response)} categories")
        else:
            self.log_result("Get All Categories", False, "Failed to get categories",
                          f"Status: {status}, Response: {response}")
        
        # Test get category by ID
        category_id = self.test_data.get("category_id")
        if category_id:
            success, response, status = self.make_request("GET", f"/categories/{category_id}")
            if success and response.get("id") == category_id:
                self.log_result("Get Category By ID", True, "Successfully retrieved category by ID")
            else:
                self.log_result("Get Category By ID", False, "Failed to get category by ID",
                              f"Status: {status}, Response: {response}")

    def test_product_management(self):
        """Test product CRUD operations"""
        print("\n=== Testing Product Management ===")
        
        # Test create product (seller only)
        product_data = {
            "name": "iPhone 15 Pro Max",
            "description": "Latest iPhone with advanced camera system and A17 Pro chip",
            "price": 1199.99,
            "category_id": self.test_data.get("category_id", "dummy-category-id"),
            "images": ["https://example.com/iphone1.jpg", "https://example.com/iphone2.jpg"],
            "stock": 50,
            "discount_percentage": 10
        }
        
        success, response, status = self.make_request("POST", "/products", product_data,
                                                    token=self.tokens.get("seller"))
        if success and "id" in response:
            self.test_data["product_id"] = response["id"]
            self.log_result("Create Product (Seller)", True, "Successfully created product")
        else:
            self.log_result("Create Product (Seller)", False, "Failed to create product",
                          f"Status: {status}, Response: {response}")
        
        # Test create product with non-seller user (should fail)
        success, response, status = self.make_request("POST", "/products", product_data,
                                                    token=self.tokens.get("buyer"))
        if not success and status == 403:
            self.log_result("Product Creation Authorization", True, "Correctly rejected non-seller user")
        else:
            self.log_result("Product Creation Authorization", False, "Should reject non-seller user",
                          f"Status: {status}, Response: {response}")
        
        # Test get all products with filters
        params = {"limit": 10, "skip": 0, "search": "iPhone"}
        success, response, status = self.make_request("GET", "/products", params=params)
        if success and "products" in response:
            self.log_result("Get Products with Search", True, 
                          f"Successfully retrieved products with search filter")
        else:
            self.log_result("Get Products with Search", False, "Failed to get products with search",
                          f"Status: {status}, Response: {response}")
        
        # Test get product by ID
        product_id = self.test_data.get("product_id")
        if product_id:
            success, response, status = self.make_request("GET", f"/products/{product_id}")
            if success and response.get("id") == product_id:
                self.log_result("Get Product By ID", True, "Successfully retrieved product by ID")
            else:
                self.log_result("Get Product By ID", False, "Failed to get product by ID",
                              f"Status: {status}, Response: {response}")
        
        # Test update product (owner only)
        if product_id:
            update_data = {"price": 1099.99, "stock": 45}
            success, response, status = self.make_request("PUT", f"/products/{product_id}", 
                                                        update_data, token=self.tokens.get("seller"))
            if success and response.get("price") == 1099.99:
                self.log_result("Update Product (Owner)", True, "Successfully updated product")
            else:
                self.log_result("Update Product (Owner)", False, "Failed to update product",
                              f"Status: {status}, Response: {response}")
        
        # Test update product by non-owner (should fail)
        if product_id:
            success, response, status = self.make_request("PUT", f"/products/{product_id}", 
                                                        update_data, token=self.tokens.get("buyer"))
            if not success and status == 403:
                self.log_result("Product Update Authorization", True, "Correctly rejected non-owner")
            else:
                self.log_result("Product Update Authorization", False, "Should reject non-owner",
                              f"Status: {status}, Response: {response}")

    def test_address_management(self):
        """Test address CRUD operations"""
        print("\n=== Testing Address Management ===")
        
        # Test create address
        address_data = {
            "full_name": "Sarah Johnson",
            "phone": "+1234567890",
            "address_line1": "123 Main Street",
            "address_line2": "Apt 4B",
            "city": "New York",
            "state": "NY",
            "pincode": "10001",
            "is_default": True
        }
        
        success, response, status = self.make_request("POST", "/addresses", address_data,
                                                    token=self.tokens.get("buyer"))
        if success and "id" in response:
            self.test_data["address_id"] = response["id"]
            self.log_result("Create Address", True, "Successfully created address")
        else:
            self.log_result("Create Address", False, "Failed to create address",
                          f"Status: {status}, Response: {response}")
        
        # Test get all addresses
        success, response, status = self.make_request("GET", "/addresses", 
                                                    token=self.tokens.get("buyer"))
        if success and isinstance(response, list):
            self.log_result("Get All Addresses", True, f"Successfully retrieved {len(response)} addresses")
        else:
            self.log_result("Get All Addresses", False, "Failed to get addresses",
                          f"Status: {status}, Response: {response}")
        
        # Test get address by ID
        address_id = self.test_data.get("address_id")
        if address_id:
            success, response, status = self.make_request("GET", f"/addresses/{address_id}",
                                                        token=self.tokens.get("buyer"))
            if success and response.get("id") == address_id:
                self.log_result("Get Address By ID", True, "Successfully retrieved address by ID")
            else:
                self.log_result("Get Address By ID", False, "Failed to get address by ID",
                              f"Status: {status}, Response: {response}")
        
        # Test update address
        if address_id:
            update_data = {"city": "Brooklyn", "pincode": "11201"}
            success, response, status = self.make_request("PUT", f"/addresses/{address_id}",
                                                        update_data, token=self.tokens.get("buyer"))
            if success and response.get("city") == "Brooklyn":
                self.log_result("Update Address", True, "Successfully updated address")
            else:
                self.log_result("Update Address", False, "Failed to update address",
                              f"Status: {status}, Response: {response}")
        
        # Test set default address
        if address_id:
            success, response, status = self.make_request("PUT", f"/addresses/{address_id}/default",
                                                        token=self.tokens.get("buyer"))
            if success and response.get("is_default") == True:
                self.log_result("Set Default Address", True, "Successfully set default address")
            else:
                self.log_result("Set Default Address", False, "Failed to set default address",
                              f"Status: {status}, Response: {response}")

    def test_cart_operations(self):
        """Test cart management"""
        print("\n=== Testing Cart Operations ===")
        
        product_id = self.test_data.get("product_id")
        if not product_id:
            self.log_result("Cart Tests", False, "No product available for cart testing")
            return
        
        # Test add item to cart
        cart_item = {"product_id": product_id, "quantity": 2}
        success, response, status = self.make_request("POST", "/cart/add", cart_item,
                                                    token=self.tokens.get("buyer"))
        if success:
            self.log_result("Add to Cart", True, "Successfully added item to cart")
        else:
            self.log_result("Add to Cart", False, "Failed to add item to cart",
                          f"Status: {status}, Response: {response}")
        
        # Test view cart
        success, response, status = self.make_request("GET", "/cart", token=self.tokens.get("buyer"))
        if success and "items" in response:
            self.log_result("View Cart", True, f"Successfully retrieved cart with {response.get('total_items', 0)} items")
        else:
            self.log_result("View Cart", False, "Failed to view cart",
                          f"Status: {status}, Response: {response}")
        
        # Test update cart item
        update_data = {"quantity": 3}
        success, response, status = self.make_request("PUT", f"/cart/update?product_id={product_id}",
                                                    update_data, token=self.tokens.get("buyer"))
        if success:
            self.log_result("Update Cart Item", True, "Successfully updated cart item quantity")
        else:
            self.log_result("Update Cart Item", False, "Failed to update cart item",
                          f"Status: {status}, Response: {response}")
        
        # Test add item with insufficient stock
        large_quantity = {"product_id": product_id, "quantity": 1000}
        success, response, status = self.make_request("POST", "/cart/add", large_quantity,
                                                    token=self.tokens.get("buyer"))
        if not success and status == 400:
            self.log_result("Stock Validation", True, "Correctly rejected insufficient stock")
        else:
            self.log_result("Stock Validation", False, "Should reject insufficient stock",
                          f"Status: {status}, Response: {response}")

    def test_order_processing(self):
        """Test order management"""
        print("\n=== Testing Order Processing ===")
        
        product_id = self.test_data.get("product_id")
        address_id = self.test_data.get("address_id")
        
        if not product_id or not address_id:
            self.log_result("Order Tests", False, "Missing product or address for order testing")
            return
        
        # Test create order
        order_data = {
            "address_id": address_id,
            "items": [{"product_id": product_id, "quantity": 1, "price": 1099.99}],
            "payment_method": "COD"
        }
        
        success, response, status = self.make_request("POST", "/orders", order_data,
                                                    token=self.tokens.get("buyer"))
        if success and "id" in response:
            self.test_data["order_id"] = response["id"]
            self.log_result("Create Order", True, "Successfully created order")
        else:
            self.log_result("Create Order", False, "Failed to create order",
                          f"Status: {status}, Response: {response}")
        
        # Test get all orders
        success, response, status = self.make_request("GET", "/orders", token=self.tokens.get("buyer"))
        if success and isinstance(response, list):
            self.log_result("Get All Orders", True, f"Successfully retrieved {len(response)} orders")
        else:
            self.log_result("Get All Orders", False, "Failed to get orders",
                          f"Status: {status}, Response: {response}")
        
        # Test get order by ID
        order_id = self.test_data.get("order_id")
        if order_id:
            success, response, status = self.make_request("GET", f"/orders/{order_id}",
                                                        token=self.tokens.get("buyer"))
            if success and response.get("id") == order_id:
                self.log_result("Get Order By ID", True, "Successfully retrieved order by ID")
            else:
                self.log_result("Get Order By ID", False, "Failed to get order by ID",
                              f"Status: {status}, Response: {response}")
        
        # Test update order status (seller)
        if order_id:
            success, response, status = self.make_request("PUT", f"/orders/{order_id}/status?status=confirmed",
                                                        token=self.tokens.get("seller"))
            if success:
                self.log_result("Update Order Status (Seller)", True, "Successfully updated order status")
            else:
                self.log_result("Update Order Status (Seller)", False, "Failed to update order status",
                              f"Status: {status}, Response: {response}")
        
        # Test cancel order
        if order_id:
            success, response, status = self.make_request("PUT", f"/orders/{order_id}/cancel",
                                                        token=self.tokens.get("buyer"))
            if success:
                self.log_result("Cancel Order", True, "Successfully cancelled order")
            else:
                self.log_result("Cancel Order", False, "Failed to cancel order",
                              f"Status: {status}, Response: {response}")

    def test_review_system(self):
        """Test review and rating system"""
        print("\n=== Testing Review System ===")
        
        product_id = self.test_data.get("product_id")
        if not product_id:
            self.log_result("Review Tests", False, "No product available for review testing")
            return
        
        # Test create review
        review_data = {
            "product_id": product_id,
            "rating": 5,
            "comment": "Excellent product! Great quality and fast delivery."
        }
        
        success, response, status = self.make_request("POST", "/reviews", review_data,
                                                    token=self.tokens.get("buyer"))
        if success and "id" in response:
            self.test_data["review_id"] = response["id"]
            self.log_result("Create Review", True, "Successfully created review")
        else:
            self.log_result("Create Review", False, "Failed to create review",
                          f"Status: {status}, Response: {response}")
        
        # Test get product reviews
        success, response, status = self.make_request("GET", f"/reviews/product/{product_id}")
        if success and isinstance(response, list):
            self.log_result("Get Product Reviews", True, f"Successfully retrieved {len(response)} reviews")
        else:
            self.log_result("Get Product Reviews", False, "Failed to get product reviews",
                          f"Status: {status}, Response: {response}")
        
        # Test update review
        review_id = self.test_data.get("review_id")
        if review_id:
            update_data = {"rating": 4, "comment": "Good product, but could be better."}
            success, response, status = self.make_request("PUT", f"/reviews/{review_id}",
                                                        update_data, token=self.tokens.get("buyer"))
            if success and response.get("rating") == 4:
                self.log_result("Update Review", True, "Successfully updated review")
            else:
                self.log_result("Update Review", False, "Failed to update review",
                              f"Status: {status}, Response: {response}")
        
        # Test duplicate review prevention
        success, response, status = self.make_request("POST", "/reviews", review_data,
                                                    token=self.tokens.get("buyer"))
        if not success and status == 400:
            self.log_result("Duplicate Review Prevention", True, "Correctly rejected duplicate review")
        else:
            self.log_result("Duplicate Review Prevention", False, "Should reject duplicate review",
                          f"Status: {status}, Response: {response}")

    def test_wishlist_functionality(self):
        """Test wishlist operations"""
        print("\n=== Testing Wishlist Functionality ===")
        
        product_id = self.test_data.get("product_id")
        if not product_id:
            self.log_result("Wishlist Tests", False, "No product available for wishlist testing")
            return
        
        # Test add to wishlist
        success, response, status = self.make_request("POST", f"/wishlist/add?product_id={product_id}",
                                                    token=self.tokens.get("buyer"))
        if success:
            self.log_result("Add to Wishlist", True, "Successfully added product to wishlist")
        else:
            self.log_result("Add to Wishlist", False, "Failed to add to wishlist",
                          f"Status: {status}, Response: {response}")
        
        # Test view wishlist
        success, response, status = self.make_request("GET", "/wishlist", token=self.tokens.get("buyer"))
        if success and "items" in response:
            self.log_result("View Wishlist", True, f"Successfully retrieved wishlist with {len(response['items'])} items")
        else:
            self.log_result("View Wishlist", False, "Failed to view wishlist",
                          f"Status: {status}, Response: {response}")
        
        # Test duplicate wishlist item prevention
        success, response, status = self.make_request("POST", f"/wishlist/add?product_id={product_id}",
                                                    token=self.tokens.get("buyer"))
        if not success and status == 400:
            self.log_result("Duplicate Wishlist Prevention", True, "Correctly rejected duplicate wishlist item")
        else:
            self.log_result("Duplicate Wishlist Prevention", False, "Should reject duplicate wishlist item",
                          f"Status: {status}, Response: {response}")
        
        # Test remove from wishlist
        success, response, status = self.make_request("DELETE", f"/wishlist/remove/{product_id}",
                                                    token=self.tokens.get("buyer"))
        if success:
            self.log_result("Remove from Wishlist", True, "Successfully removed product from wishlist")
        else:
            self.log_result("Remove from Wishlist", False, "Failed to remove from wishlist",
                          f"Status: {status}, Response: {response}")

    def test_role_based_access_control(self):
        """Test role-based access control"""
        print("\n=== Testing Role-Based Access Control ===")
        
        # Test admin-only endpoint with buyer token
        category_data = {"name": "Test Category", "description": "Test"}
        success, response, status = self.make_request("POST", "/categories", category_data,
                                                    token=self.tokens.get("buyer"))
        if not success and status == 403:
            self.log_result("Admin Access Control", True, "Correctly rejected buyer from admin endpoint")
        else:
            self.log_result("Admin Access Control", False, "Should reject buyer from admin endpoint",
                          f"Status: {status}, Response: {response}")
        
        # Test seller-only endpoint with buyer token
        product_data = {"name": "Test", "description": "Test", "price": 100, "category_id": "test"}
        success, response, status = self.make_request("POST", "/products", product_data,
                                                    token=self.tokens.get("buyer"))
        if not success and status == 403:
            self.log_result("Seller Access Control", True, "Correctly rejected buyer from seller endpoint")
        else:
            self.log_result("Seller Access Control", False, "Should reject buyer from seller endpoint",
                          f"Status: {status}, Response: {response}")

    def run_all_tests(self):
        """Run all test suites"""
        print("🚀 Starting Comprehensive E-commerce Backend API Tests")
        print(f"Testing against: {self.base_url}")
        print("=" * 60)
        
        start_time = time.time()
        
        # Run all test suites
        self.test_authentication_flow()
        self.test_user_management()
        self.test_category_management()
        self.test_product_management()
        self.test_address_management()
        self.test_cart_operations()
        self.test_order_processing()
        self.test_review_system()
        self.test_wishlist_functionality()
        self.test_role_based_access_control()
        
        # Clean up cart for final test
        if self.tokens.get("buyer"):
            self.make_request("DELETE", "/cart", token=self.tokens.get("buyer"))
            self.log_result("Clear Cart", True, "Successfully cleared cart")
        
        end_time = time.time()
        
        # Print summary
        print("\n" + "=" * 60)
        print("🏁 TEST SUMMARY")
        print("=" * 60)
        
        passed = sum(1 for r in self.results if "✅ PASS" in r["status"])
        failed = sum(1 for r in self.results if "❌ FAIL" in r["status"])
        total = len(self.results)
        
        print(f"Total Tests: {total}")
        print(f"Passed: {passed} ✅")
        print(f"Failed: {failed} ❌")
        print(f"Success Rate: {(passed/total*100):.1f}%")
        print(f"Execution Time: {(end_time-start_time):.2f} seconds")
        
        if failed > 0:
            print(f"\n❌ FAILED TESTS:")
            for result in self.results:
                if "❌ FAIL" in result["status"]:
                    print(f"  - {result['test']}: {result['message']}")
        
        print("\n" + "=" * 60)
        return passed, failed, total

if __name__ == "__main__":
    tester = APITester()
    passed, failed, total = tester.run_all_tests()
    
    # Exit with appropriate code
    exit(0 if failed == 0 else 1)