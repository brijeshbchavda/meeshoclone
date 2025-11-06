// Mock data for Meesho clone

export const categories = [
  { id: 1, name: "Women Ethnic", icon: "👗", image: "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=400" },
  { id: 2, name: "Women Western", icon: "👚", image: "https://images.unsplash.com/photo-1515372039744-b8f02a3ae446?w=400" },
  { id: 3, name: "Men", icon: "👔", image: "https://images.unsplash.com/photo-1617127365659-c47fa864d8bc?w=400" },
  { id: 4, name: "Kids", icon: "👶", image: "https://images.unsplash.com/photo-1503944583220-79d8926ad5e2?w=400" },
  { id: 5, name: "Home & Kitchen", icon: "🏠", image: "https://images.unsplash.com/photo-1556911220-bff31c812dba?w=400" },
  { id: 6, name: "Beauty & Health", icon: "💄", image: "https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=400" },
  { id: 7, name: "Jewellery & Accessories", icon: "💍", image: "https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=400" },
  { id: 8, name: "Bags & Footwear", icon: "👜", image: "https://images.unsplash.com/photo-1491553895911-0055eca6402d?w=400" },
  { id: 9, name: "Electronics", icon: "📱", image: "https://images.unsplash.com/photo-1468495244123-6c6c332eeece?w=400" }
];

export const products = [
  {
    id: 1,
    name: "Women Printed Rayon Kurti",
    price: 299,
    originalPrice: 1299,
    discount: 77,
    rating: 4.2,
    reviews: 1234,
    image: "https://images.unsplash.com/photo-1583391733981-5efe69e4adf7?w=600",
    images: [
      "https://images.unsplash.com/photo-1583391733981-5efe69e4adf7?w=600",
      "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=600",
      "https://images.unsplash.com/photo-1612722432474-b971cdcea546?w=600"
    ],
    category: "Women Ethnic",
    categoryId: 1,
    freeDelivery: true,
    cashOnDelivery: true,
    sizes: ["S", "M", "L", "XL", "XXL"],
    colors: ["Pink", "Blue", "Yellow"],
    description: "Beautiful printed rayon kurti perfect for daily wear. Comfortable and stylish.",
    details: "Material: Rayon\nPattern: Printed\nSleeve: 3/4 Sleeve\nOccasion: Casual"
  },
  {
    id: 2,
    name: "Men Cotton Slim Fit Shirt",
    price: 399,
    originalPrice: 999,
    discount: 60,
    rating: 4.0,
    reviews: 856,
    image: "https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?w=600",
    images: [
      "https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?w=600",
      "https://images.unsplash.com/photo-1617127365659-c47fa864d8bc?w=600"
    ],
    category: "Men",
    categoryId: 3,
    freeDelivery: true,
    cashOnDelivery: true,
    sizes: ["S", "M", "L", "XL"],
    colors: ["White", "Blue", "Black"],
    description: "Premium cotton shirt with slim fit design. Perfect for office and casual wear.",
    details: "Material: Cotton\nFit: Slim Fit\nSleeve: Full Sleeve\nOccasion: Formal"
  },
  {
    id: 3,
    name: "Designer Saree with Blouse",
    price: 599,
    originalPrice: 2499,
    discount: 76,
    rating: 4.5,
    reviews: 2341,
    image: "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=600",
    images: [
      "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=600",
      "https://images.unsplash.com/photo-1583391733865-0b8c9b9c8c22?w=600"
    ],
    category: "Women Ethnic",
    categoryId: 1,
    freeDelivery: true,
    cashOnDelivery: true,
    colors: ["Red", "Pink", "Green", "Blue"],
    description: "Elegant designer saree with matching blouse piece. Perfect for parties and weddings.",
    details: "Material: Georgette\nLength: 5.5m\nBlouse: Included\nOccasion: Party & Wedding"
  },
  {
    id: 4,
    name: "Women Western Top",
    price: 249,
    originalPrice: 799,
    discount: 69,
    rating: 3.9,
    reviews: 567,
    image: "https://images.unsplash.com/photo-1515372039744-b8f02a3ae446?w=600",
    images: [
      "https://images.unsplash.com/photo-1515372039744-b8f02a3ae446?w=600"
    ],
    category: "Women Western",
    categoryId: 2,
    freeDelivery: false,
    cashOnDelivery: true,
    sizes: ["S", "M", "L", "XL"],
    colors: ["Black", "White", "Red"],
    description: "Trendy western top for casual outings. Comfortable fabric and modern design.",
    details: "Material: Polyester\nSleeve: Sleeveless\nOccasion: Casual"
  },
  {
    id: 5,
    name: "Kids Printed T-Shirt",
    price: 199,
    originalPrice: 499,
    discount: 60,
    rating: 4.3,
    reviews: 423,
    image: "https://images.unsplash.com/photo-1503944583220-79d8926ad5e2?w=600",
    images: [
      "https://images.unsplash.com/photo-1503944583220-79d8926ad5e2?w=600"
    ],
    category: "Kids",
    categoryId: 4,
    freeDelivery: true,
    cashOnDelivery: true,
    sizes: ["2-3Y", "4-5Y", "6-7Y", "8-9Y"],
    colors: ["Blue", "Red", "Yellow"],
    description: "Colorful printed t-shirt for kids. Soft and comfortable fabric.",
    details: "Material: Cotton\nSleeve: Half Sleeve\nAge: 2-9 Years"
  },
  {
    id: 6,
    name: "Home Decor Cushion Cover Set",
    price: 299,
    originalPrice: 999,
    discount: 70,
    rating: 4.1,
    reviews: 789,
    image: "https://images.unsplash.com/photo-1556911220-bff31c812dba?w=600",
    images: [
      "https://images.unsplash.com/photo-1556911220-bff31c812dba?w=600"
    ],
    category: "Home & Kitchen",
    categoryId: 5,
    freeDelivery: true,
    cashOnDelivery: true,
    colors: ["Multicolor"],
    description: "Beautiful cushion cover set to decorate your home. Set of 5 pieces.",
    details: "Material: Cotton\nSize: 16x16 inch\nQuantity: 5 pieces"
  },
  {
    id: 7,
    name: "Makeup Brush Set",
    price: 199,
    originalPrice: 799,
    discount: 75,
    rating: 4.4,
    reviews: 1567,
    image: "https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=600",
    images: [
      "https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=600"
    ],
    category: "Beauty & Health",
    categoryId: 6,
    freeDelivery: false,
    cashOnDelivery: true,
    colors: ["Pink", "Black"],
    description: "Professional makeup brush set with 12 pieces. Perfect for all makeup needs.",
    details: "Quantity: 12 pieces\nMaterial: Synthetic Hair\nIncludes: Pouch"
  },
  {
    id: 8,
    name: "Artificial Jewellery Necklace Set",
    price: 349,
    originalPrice: 1499,
    discount: 77,
    rating: 4.2,
    reviews: 934,
    image: "https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=600",
    images: [
      "https://images.unsplash.com/photo-1515562141207-7a88fb7ce338?w=600"
    ],
    category: "Jewellery & Accessories",
    categoryId: 7,
    freeDelivery: true,
    cashOnDelivery: true,
    colors: ["Gold", "Silver"],
    description: "Elegant artificial jewellery necklace set with earrings. Perfect for parties.",
    details: "Material: Alloy\nPlating: Gold\nOccasion: Party"
  },
  {
    id: 9,
    name: "Women Handbag",
    price: 399,
    originalPrice: 1299,
    discount: 69,
    rating: 4.0,
    reviews: 645,
    image: "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=600",
    images: [
      "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=600"
    ],
    category: "Bags & Footwear",
    categoryId: 8,
    freeDelivery: true,
    cashOnDelivery: true,
    colors: ["Black", "Brown", "Beige"],
    description: "Stylish handbag for women. Spacious and perfect for daily use.",
    details: "Material: PU Leather\nSize: Medium\nCompartments: 3"
  },
  {
    id: 10,
    name: "Men Sports Shoes",
    price: 599,
    originalPrice: 1999,
    discount: 70,
    rating: 4.3,
    reviews: 1123,
    image: "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600",
    images: [
      "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600"
    ],
    category: "Bags & Footwear",
    categoryId: 8,
    freeDelivery: true,
    cashOnDelivery: true,
    sizes: ["7", "8", "9", "10"],
    colors: ["Black", "White", "Blue"],
    description: "Comfortable sports shoes for men. Perfect for running and gym.",
    details: "Material: Mesh\nSole: Rubber\nOccasion: Sports"
  },
  {
    id: 11,
    name: "Wireless Bluetooth Earphones",
    price: 399,
    originalPrice: 1999,
    discount: 80,
    rating: 4.1,
    reviews: 2345,
    image: "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=600",
    images: [
      "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=600"
    ],
    category: "Electronics",
    categoryId: 9,
    freeDelivery: true,
    cashOnDelivery: true,
    colors: ["Black", "White"],
    description: "High quality wireless earphones with noise cancellation. Long battery life.",
    details: "Battery: 24 hours\nBluetooth: 5.0\nFeatures: Noise Cancellation"
  },
  {
    id: 12,
    name: "Cotton Bedsheet Set",
    price: 499,
    originalPrice: 1999,
    discount: 75,
    rating: 4.4,
    reviews: 1890,
    image: "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=600",
    images: [
      "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=600"
    ],
    category: "Home & Kitchen",
    categoryId: 5,
    freeDelivery: true,
    cashOnDelivery: true,
    colors: ["Blue", "Pink", "White"],
    description: "Premium cotton bedsheet set with 2 pillow covers. Double bed size.",
    details: "Material: Cotton\nSize: Double Bed\nIncludes: 2 Pillow Covers"
  }
];

// Generate more products by duplicating with variations
for (let i = 13; i <= 50; i++) {
  const baseProduct = products[i % 12];
  products.push({
    ...baseProduct,
    id: i,
    name: `${baseProduct.name} - Variant ${i}`,
    price: baseProduct.price + Math.floor(Math.random() * 200),
    originalPrice: baseProduct.originalPrice + Math.floor(Math.random() * 500),
    rating: (3.5 + Math.random() * 1.5).toFixed(1),
    reviews: Math.floor(Math.random() * 3000) + 100
  });
}

export const banners = [
  {
    id: 1,
    image: "https://images.unsplash.com/photo-1607082348824-0a96f2a4b9da?w=1200",
    title: "Lowest Prices",
    subtitle: "Best Deals on Fashion"
  },
  {
    id: 2,
    image: "https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=1200",
    title: "Mega Sale",
    subtitle: "Up to 80% OFF"
  },
  {
    id: 3,
    image: "https://images.unsplash.com/photo-1601924994987-69e26d50dc26?w=1200",
    title: "New Arrivals",
    subtitle: "Shop Latest Trends"
  }
];

export const mockUser = {
  id: 1,
  name: "Demo User",
  email: "demo@meesho.com",
  phone: "+91 9876543210",
  addresses: [
    {
      id: 1,
      name: "Home",
      phone: "+91 9876543210",
      address: "123, MG Road, Bangalore",
      pincode: "560001",
      city: "Bangalore",
      state: "Karnataka",
      isDefault: true
    }
  ]
};
