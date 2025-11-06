import React from 'react';
import { Link } from 'react-router-dom';
import { Facebook, Twitter, Instagram, Youtube } from 'lucide-react';

const Footer = () => {
  return (
    <footer className="bg-gray-900 text-gray-300 mt-16">
      <div className="container mx-auto px-4 py-12">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          {/* Shop */}
          <div>
            <h3 className="text-white font-bold text-lg mb-4">Shop</h3>
            <ul className="space-y-2">
              <li><Link to="/category/1" className="hover:text-white transition">Women Ethnic</Link></li>
              <li><Link to="/category/2" className="hover:text-white transition">Women Western</Link></li>
              <li><Link to="/category/3" className="hover:text-white transition">Men</Link></li>
              <li><Link to="/category/4" className="hover:text-white transition">Kids</Link></li>
              <li><Link to="/category/5" className="hover:text-white transition">Home & Kitchen</Link></li>
            </ul>
          </div>

          {/* About Us */}
          <div>
            <h3 className="text-white font-bold text-lg mb-4">About Us</h3>
            <ul className="space-y-2">
              <li><Link to="#" className="hover:text-white transition">Our Story</Link></li>
              <li><Link to="#" className="hover:text-white transition">Careers</Link></li>
              <li><Link to="#" className="hover:text-white transition">Blog</Link></li>
              <li><Link to="#" className="hover:text-white transition">Press</Link></li>
              <li><Link to="#" className="hover:text-white transition">Contact</Link></li>
            </ul>
          </div>

          {/* Help & Support */}
          <div>
            <h3 className="text-white font-bold text-lg mb-4">Help & Support</h3>
            <ul className="space-y-2">
              <li><Link to="#" className="hover:text-white transition">FAQ</Link></li>
              <li><Link to="#" className="hover:text-white transition">Shipping</Link></li>
              <li><Link to="#" className="hover:text-white transition">Returns</Link></li>
              <li><Link to="#" className="hover:text-white transition">Track Order</Link></li>
              <li><Link to="#" className="hover:text-white transition">Report Infringement</Link></li>
            </ul>
          </div>

          {/* Connect */}
          <div>
            <h3 className="text-white font-bold text-lg mb-4">Connect With Us</h3>
            <div className="flex gap-4 mb-4">
              <a href="#" className="bg-gray-800 p-2 rounded-full hover:bg-purple-600 transition">
                <Facebook className="w-5 h-5" />
              </a>
              <a href="#" className="bg-gray-800 p-2 rounded-full hover:bg-purple-600 transition">
                <Twitter className="w-5 h-5" />
              </a>
              <a href="#" className="bg-gray-800 p-2 rounded-full hover:bg-purple-600 transition">
                <Instagram className="w-5 h-5" />
              </a>
              <a href="#" className="bg-gray-800 p-2 rounded-full hover:bg-purple-600 transition">
                <Youtube className="w-5 h-5" />
              </a>
            </div>
            <p className="text-sm">Download the Meesho App</p>
          </div>
        </div>

        <div className="border-t border-gray-800 mt-8 pt-8 text-center text-sm">
          <p>© 2025 Meesho Clone. All rights reserved.</p>
          <div className="flex justify-center gap-6 mt-4">
            <Link to="#" className="hover:text-white transition">Privacy Policy</Link>
            <Link to="#" className="hover:text-white transition">Terms & Conditions</Link>
            <Link to="#" className="hover:text-white transition">Grievance Redressal</Link>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
