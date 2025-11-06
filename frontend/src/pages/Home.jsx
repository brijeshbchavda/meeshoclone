import React, { useState, useEffect } from 'react';
import { products, banners, categories } from '../mockData';
import ProductCard from '../components/ProductCard';
import { ChevronLeft, ChevronRight } from 'lucide-react';

const Home = () => {
  const [currentBanner, setCurrentBanner] = useState(0);
  const [displayedProducts, setDisplayedProducts] = useState(products.slice(0, 20));

  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentBanner((prev) => (prev + 1) % banners.length);
    }, 4000);
    return () => clearInterval(timer);
  }, []);

  const nextBanner = () => {
    setCurrentBanner((prev) => (prev + 1) % banners.length);
  };

  const prevBanner = () => {
    setCurrentBanner((prev) => (prev - 1 + banners.length) % banners.length);
  };

  const loadMoreProducts = () => {
    const currentLength = displayedProducts.length;
    const moreProducts = products.slice(currentLength, currentLength + 20);
    setDisplayedProducts([...displayedProducts, ...moreProducts]);
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Hero Banner */}
      <div className="relative w-full h-[400px] md:h-[500px] overflow-hidden bg-gradient-to-r from-purple-600 to-pink-500">
        <div className="absolute inset-0 flex transition-transform duration-500 ease-out"
             style={{ transform: `translateX(-${currentBanner * 100}%)` }}>
          {banners.map((banner, index) => (
            <div key={banner.id} className="min-w-full h-full relative">
              <img
                src={banner.image}
                alt={banner.title}
                className="w-full h-full object-cover"
              />
              <div className="absolute inset-0 bg-black bg-opacity-40 flex items-center justify-center">
                <div className="text-center text-white">
                  <h2 className="text-4xl md:text-6xl font-bold mb-4">{banner.title}</h2>
                  <p className="text-xl md:text-2xl">{banner.subtitle}</p>
                </div>
              </div>
            </div>
          ))}
        </div>
        
        <button
          onClick={prevBanner}
          className="absolute left-4 top-1/2 transform -translate-y-1/2 bg-white bg-opacity-50 hover:bg-opacity-75 p-2 rounded-full transition"
        >
          <ChevronLeft className="w-6 h-6 text-gray-800" />
        </button>
        <button
          onClick={nextBanner}
          className="absolute right-4 top-1/2 transform -translate-y-1/2 bg-white bg-opacity-50 hover:bg-opacity-75 p-2 rounded-full transition"
        >
          <ChevronRight className="w-6 h-6 text-gray-800" />
        </button>
        
        <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 flex gap-2">
          {banners.map((_, index) => (
            <button
              key={index}
              onClick={() => setCurrentBanner(index)}
              className={`w-3 h-3 rounded-full transition ${
                index === currentBanner ? 'bg-white' : 'bg-white bg-opacity-50'
              }`}
            />
          ))}
        </div>
      </div>

      {/* Featured Categories */}
      <div className="container mx-auto px-4 py-8">
        <h2 className="text-2xl md:text-3xl font-bold mb-6">Shop by Category</h2>
        <div className="grid grid-cols-3 md:grid-cols-4 lg:grid-cols-6 gap-4">
          {categories.map((category) => (
            <a
              key={category.id}
              href={`/category/${category.id}`}
              className="flex flex-col items-center gap-3 p-4 bg-white rounded-lg shadow-sm hover:shadow-md transition group"
            >
              <div className="w-20 h-20 md:w-24 md:h-24 rounded-full overflow-hidden group-hover:scale-110 transition-transform">
                <img
                  src={category.image}
                  alt={category.name}
                  className="w-full h-full object-cover"
                />
              </div>
              <span className="text-sm md:text-base font-medium text-center">{category.name}</span>
            </a>
          ))}
        </div>
      </div>

      {/* Products Section */}
      <div className="container mx-auto px-4 py-8">
        <div className="flex items-center justify-between mb-6">
          <h2 className="text-2xl md:text-3xl font-bold">Products For You</h2>
          <div className="text-sm text-gray-600">{displayedProducts.length} of {products.length} products</div>
        </div>
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4">
          {displayedProducts.map((product) => (
            <ProductCard key={product.id} product={product} />
          ))}
        </div>
        
        {displayedProducts.length < products.length && (
          <div className="text-center mt-8">
            <button
              onClick={loadMoreProducts}
              className="bg-gradient-to-r from-purple-600 to-pink-500 text-white px-8 py-3 rounded-lg font-medium hover:shadow-lg transition"
            >
              Load More Products
            </button>
          </div>
        )}
      </div>

      {/* Trust Badges */}
      <div className="bg-white py-12 mt-8">
        <div className="container mx-auto px-4">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8 text-center">
            <div>
              <div className="text-4xl font-bold text-purple-600 mb-2">100%</div>
              <div className="text-gray-600">Quality Products</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-purple-600 mb-2">7 Days</div>
              <div className="text-gray-600">Easy Returns</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-purple-600 mb-2">COD</div>
              <div className="text-gray-600">Cash on Delivery</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-purple-600 mb-2">Free</div>
              <div className="text-gray-600">Delivery Available</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Home;
