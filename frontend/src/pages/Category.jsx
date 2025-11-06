import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { products, categories } from '../mockData';
import ProductCard from '../components/ProductCard';
import { SlidersHorizontal } from 'lucide-react';
import { Button } from '../components/ui/button';

const Category = () => {
  const { id } = useParams();
  const [category, setCategory] = useState(null);
  const [filteredProducts, setFilteredProducts] = useState([]);
  const [sortBy, setSortBy] = useState('popular');
  const [priceRange, setPriceRange] = useState([0, 10000]);
  const [showFilters, setShowFilters] = useState(false);

  useEffect(() => {
    const foundCategory = categories.find(c => c.id === parseInt(id));
    setCategory(foundCategory);
    
    if (foundCategory) {
      let filtered = products.filter(p => p.categoryId === foundCategory.id);
      
      // Apply price filter
      filtered = filtered.filter(p => p.price >= priceRange[0] && p.price <= priceRange[1]);
      
      // Apply sorting
      switch (sortBy) {
        case 'price-low':
          filtered.sort((a, b) => a.price - b.price);
          break;
        case 'price-high':
          filtered.sort((a, b) => b.price - a.price);
          break;
        case 'rating':
          filtered.sort((a, b) => b.rating - a.rating);
          break;
        case 'discount':
          filtered.sort((a, b) => b.discount - a.discount);
          break;
        default:
          // popular - no sorting needed
          break;
      }
      
      setFilteredProducts(filtered);
    }
    window.scrollTo(0, 0);
  }, [id, sortBy, priceRange]);

  if (!category) {
    return <div className="min-h-screen flex items-center justify-center">Loading...</div>;
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Category Header */}
      <div className="bg-gradient-to-r from-purple-600 to-pink-500 text-white py-12">
        <div className="container mx-auto px-4">
          <h1 className="text-4xl font-bold mb-2">{category.name}</h1>
          <p className="text-lg opacity-90">{filteredProducts.length} products available</p>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        <div className="flex flex-col lg:flex-row gap-8">
          {/* Filters Sidebar */}
          <div className={`lg:w-64 ${showFilters ? 'block' : 'hidden lg:block'}`}>
            <div className="bg-white rounded-lg shadow-sm p-6 sticky top-24">
              <h2 className="text-xl font-bold mb-6">Filters</h2>
              
              {/* Sort By */}
              <div className="mb-6">
                <h3 className="font-medium mb-3">Sort By</h3>
                <select
                  value={sortBy}
                  onChange={(e) => setSortBy(e.target.value)}
                  className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:border-purple-500"
                >
                  <option value="popular">Popular</option>
                  <option value="price-low">Price: Low to High</option>
                  <option value="price-high">Price: High to Low</option>
                  <option value="rating">Highest Rated</option>
                  <option value="discount">Biggest Discount</option>
                </select>
              </div>

              {/* Price Range */}
              <div className="mb-6">
                <h3 className="font-medium mb-3">Price Range</h3>
                <div className="space-y-2">
                  <label className="flex items-center">
                    <input
                      type="radio"
                      name="price"
                      checked={priceRange[0] === 0 && priceRange[1] === 10000}
                      onChange={() => setPriceRange([0, 10000])}
                      className="mr-2"
                    />
                    All
                  </label>
                  <label className="flex items-center">
                    <input
                      type="radio"
                      name="price"
                      onChange={() => setPriceRange([0, 299])}
                      className="mr-2"
                    />
                    Under ₹299
                  </label>
                  <label className="flex items-center">
                    <input
                      type="radio"
                      name="price"
                      onChange={() => setPriceRange([300, 599])}
                      className="mr-2"
                    />
                    ₹300 - ₹599
                  </label>
                  <label className="flex items-center">
                    <input
                      type="radio"
                      name="price"
                      onChange={() => setPriceRange([600, 999])}
                      className="mr-2"
                    />
                    ₹600 - ₹999
                  </label>
                  <label className="flex items-center">
                    <input
                      type="radio"
                      name="price"
                      onChange={() => setPriceRange([1000, 10000])}
                      className="mr-2"
                    />
                    ₹1000+
                  </label>
                </div>
              </div>

              {/* Discount */}
              <div className="mb-6">
                <h3 className="font-medium mb-3">Discount</h3>
                <div className="space-y-2">
                  <label className="flex items-center">
                    <input type="checkbox" className="mr-2" />
                    50% or more
                  </label>
                  <label className="flex items-center">
                    <input type="checkbox" className="mr-2" />
                    60% or more
                  </label>
                  <label className="flex items-center">
                    <input type="checkbox" className="mr-2" />
                    70% or more
                  </label>
                </div>
              </div>

              {/* Other Filters */}
              <div>
                <h3 className="font-medium mb-3">Other Filters</h3>
                <div className="space-y-2">
                  <label className="flex items-center">
                    <input type="checkbox" className="mr-2" />
                    Free Delivery
                  </label>
                  <label className="flex items-center">
                    <input type="checkbox" className="mr-2" />
                    Cash on Delivery
                  </label>
                </div>
              </div>
            </div>
          </div>

          {/* Products Grid */}
          <div className="flex-1">
            {/* Mobile Filter Toggle */}
            <div className="lg:hidden mb-4">
              <Button
                onClick={() => setShowFilters(!showFilters)}
                className="w-full bg-white text-gray-800 border border-gray-300"
              >
                <SlidersHorizontal className="w-4 h-4 mr-2" />
                {showFilters ? 'Hide Filters' : 'Show Filters'}
              </Button>
            </div>

            <div className="grid grid-cols-2 md:grid-cols-3 xl:grid-cols-4 gap-4">
              {filteredProducts.map((product) => (
                <ProductCard key={product.id} product={product} />
              ))}
            </div>

            {filteredProducts.length === 0 && (
              <div className="text-center py-12">
                <p className="text-gray-600 text-lg">No products found matching your filters.</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Category;
