import React from 'react';
import { NavLink } from 'react-router-dom';
import { Home, Target, TestTube, Puzzle, ShieldCheck, FileText, Settings } from 'lucide-react';
import logo from '../assets/logo.svg';

const navItems = [
  { to: '/', icon: Home, label: 'Dashboard' },
  { to: '/targets', icon: Target, label: 'Targets' },
  { to: '/molecules', icon: TestTube, label: 'Molecules' },
  { to: '/docking', icon: Puzzle, label: 'Docking' },
  { to: '/admet', icon: ShieldCheck, label: 'ADMET' },
  { to: '/reports', icon: FileText, label: 'Reports' },
  { to: '/settings', icon: Settings, label: 'Settings' },
];

const Sidebar = () => {
  return (
    <aside className="w-64 flex-shrink-0 bg-card border-r border-border flex flex-col">
      <div className="h-20 flex items-center justify-center border-b border-border">
        <img src={logo} alt="Logo" className="h-10 w-10 mr-2" />
        <h1 className="text-xl font-bold text-primary">AgenticAI</h1>
      </div>
      <nav className="flex-1 px-4 py-6 space-y-2">
        {navItems.map((item) => (
          <NavLink
            key={item.to}
            to={item.to}
            className={({ isActive }) =>
              `flex items-center px-4 py-2.5 text-sm font-medium rounded-lg transition-colors duration-200 ${
                isActive
                  ? 'bg-primary/10 text-primary'
                  : 'text-muted-foreground hover:bg-muted hover:text-foreground'
              }`
            }
          >
            <item.icon className="w-5 h-5 mr-3" />
            {item.label}
          </NavLink>
        ))}
      </nav>
      <div className="p-4 border-t border-border">
        <div className="p-4 rounded-lg bg-muted text-center">
            <p className="text-xs text-muted-foreground">© 2025 AgenticAI Labs</p>
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;
