import { Heart, Github, Twitter, Linkedin } from 'lucide-react'

const Footer = () => {
  return (
    <footer className="bg-gray-900 text-white">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          {/* Company Info */}
          <div className="col-span-1 md:col-span-2">
            <h3 className="text-2xl font-bold text-primary-400 mb-4">ModernApp</h3>
            <p className="text-gray-300 mb-4 max-w-md">
              Building the future with modern web technologies. We create beautiful, 
              responsive applications that users love.
            </p>
            <div className="flex space-x-4">
              <a href="#" className="text-gray-400 hover:text-primary-400 transition-colors">
                <Github size={20} />
              </a>
              <a href="#" className="text-gray-400 hover:text-primary-400 transition-colors">
                <Twitter size={20} />
              </a>
              <a href="#" className="text-gray-400 hover:text-primary-400 transition-colors">
                <Linkedin size={20} />
              </a>
            </div>
          </div>

          {/* Quick Links */}
          <div>
            <h4 className="text-lg font-semibold mb-4">Quick Links</h4>
            <ul className="space-y-2">
              <li><a href="#" className="text-gray-300 hover:text-primary-400 transition-colors">Home</a></li>
              <li><a href="#" className="text-gray-300 hover:text-primary-400 transition-colors">About</a></li>
              <li><a href="#" className="text-gray-300 hover:text-primary-400 transition-colors">Contact</a></li>
              <li><a href="#" className="text-gray-300 hover:text-primary-400 transition-colors">Services</a></li>
            </ul>
          </div>

          {/* Contact Info */}
          <div>
            <h4 className="text-lg font-semibold mb-4">Contact</h4>
            <ul className="space-y-2 text-gray-300">
              <li>hello@modernapp.com</li>
              <li>+1 (555) 123-4567</li>
              <li>123 Innovation St<br />Tech City, TC 12345</li>
            </ul>
          </div>
        </div>

        <div className="border-t border-gray-800 mt-8 pt-8 text-center">
          <p className="text-gray-400">
            © 2024 ModernApp. Made with <Heart className="inline text-red-500" size={16} /> 
            and modern web technologies.
          </p>
        </div>
      </div>
    </footer>
  )
}

export default Footer