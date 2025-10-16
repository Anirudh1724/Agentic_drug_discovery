import React, { useContext } from 'react';
import { Search, Sun, Moon } from 'lucide-react';
import { AppContext } from '../context/AppContext';

const Navbar = () => {
  const { theme, toggleTheme } = useContext(AppContext);

  return (
    <header className="h-20 flex-shrink-0 flex items-center justify-between px-8 border-b border-border bg-card">
      <div>
        <h1 className="text-2xl font-bold text-foreground">Agentic AI-Driven Drug Discovery</h1>
        <p className="text-sm text-muted-foreground">Welcome back, Dr. Evelyn Reed</p>
      </div>
      <div className="flex items-center space-x-4">
        <div className="relative">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
          <input
            type="text"
            placeholder="Search targets or molecules..."
            className="w-64 pl-10 pr-4 py-2 text-sm bg-background border border-border rounded-lg focus:ring-2 focus:ring-primary focus:outline-none"
          />
        </div>
        <button onClick={toggleTheme} className="p-2 rounded-full hover:bg-muted">
          {theme === 'light' ? <Moon className="w-5 h-5" /> : <Sun className="w-5 h-5" />}
        </button>
      </div>
    </header>
  );
};

export default Navbar;
