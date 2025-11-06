import React from 'react';
import { Link } from 'react-router-dom';
import { Star, Share2 } from 'lucide-react';
import { Button } from './ui/button';
import { toast } from '../hooks/use-toast';

const ProductCard = ({ product }) => {
  const handleShare = (e) => {
    e.preventDefault();
    e.stopPropagation();
    toast({
      title: "Share Product",
      description: "Product link copied to clipboard!",
    });
  };

  return (
    <Link
      to={`/product/${product.id}`}
      className="bg-white rounded-lg overflow-hidden shadow-sm hover:shadow-xl transition-all duration-300 group border border-gray-100"
    >
      <div className="relative overflow-hidden aspect-square">
        <img
          src={product.image}
          alt={product.name}
          className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500"
        />
        {product.discount > 0 && (
          <div className="absolute top-2 left-2 bg-pink-500 text-white px-2 py-1 rounded text-xs font-bold">
            {product.discount}% OFF
          </div>
        )}
        <button
          onClick={handleShare}
          className="absolute top-2 right-2 bg-white p-2 rounded-full shadow-md opacity-0 group-hover:opacity-100 transition-opacity"
        >
          <Share2 className="w-4 h-4 text-purple-600" />
        </button>
      </div>
      <div className="p-3">
        <h3 className="text-sm font-medium text-gray-800 line-clamp-2 mb-2 min-h-[40px]">
          {product.name}
        </h3>
        <div className="flex items-center gap-2 mb-2">
          <span className="text-lg font-bold text-gray-900">₹{product.price}</span>
          {product.originalPrice && (
            <span className="text-sm text-gray-400 line-through">₹{product.originalPrice}</span>
          )}
        </div>
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-1">
            <div className="flex items-center gap-1 bg-green-600 text-white px-2 py-0.5 rounded text-xs font-medium">
              <Star className="w-3 h-3 fill-white" />
              <span>{product.rating}</span>
            </div>
            <span className="text-xs text-gray-500">({product.reviews})</span>
          </div>
          {product.freeDelivery && (
            <span className="text-xs text-green-600 font-medium">Free Delivery</span>
          )}
        </div>
      </div>
    </Link>
  );
};

export default ProductCard;
