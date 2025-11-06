import React from 'react';
import { Link } from 'react-router-dom';
import { categories } from '../mockData';

const CategoryBar = () => {
  return (
    <div className="bg-white shadow-sm sticky top-[130px] md:top-[108px] z-40">
      <div className="container mx-auto px-4">
        <div className="flex items-center gap-4 overflow-x-auto py-4 scrollbar-hide">
          {categories.map((category) => (
            <Link
              key={category.id}
              to={`/category/${category.id}`}
              className="flex flex-col items-center gap-2 min-w-[80px] hover:opacity-80 transition group"
            >
              <div className="w-16 h-16 rounded-full bg-gradient-to-br from-purple-100 to-pink-100 flex items-center justify-center text-2xl group-hover:scale-110 transition-transform">
                <img
                  src={category.image}
                  alt={category.name}
                  className="w-full h-full object-cover rounded-full"
                />
              </div>
              <span className="text-xs text-center font-medium text-gray-700">
                {category.name}
              </span>
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
};

export default CategoryBar;
