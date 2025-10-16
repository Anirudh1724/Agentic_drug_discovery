import React, { createContext, useState, useMemo, useEffect, useCallback } from 'react';

export const AppContext = createContext();

export const AppProvider = ({ children }) => {
  const [theme, setTheme] = useState(localStorage.getItem('theme') || 'light');
  const [targets, setTargets] = useState([]);
  const [molecules, setMolecules] = useState({});
  const [isLoading, setIsLoading] = useState(true);
  const [isViewerOpen, setIsViewerOpen] = useState(false);
  const [selectedItem, setSelectedItem] = useState(null);
  const [pipelineStatus, setPipelineStatus] = useState('idle');

  const fetchResults = useCallback(async () => {
    try {
      const response = await fetch('http://127.0.0.1:5001/get_latest_results');
      if (response.ok) {
        const data = await response.json();
        if (data.targets) {
          setTargets(data.targets);
        }
        if (data.molecules) {
          setMolecules(data.molecules);
        }
      }
    } catch (error) {
      console.error("Failed to fetch results:", error);
    }
    setIsLoading(false);
  }, []);

  useEffect(() => {
    fetchResults(); // Initial fetch
    const interval = setInterval(fetchResults, 5000); // Poll every 5 seconds
    return () => clearInterval(interval);
  }, [fetchResults]);

  const openViewer = (item) => {
    setSelectedItem(item);
    setIsViewerOpen(true);
  };

  const closeViewer = () => {
    setIsViewerOpen(false);
    setSelectedItem(null);
  };

  useEffect(() => {
    const root = window.document.documentElement;
    root.classList.remove('light', 'dark');
    root.classList.add(theme);
    localStorage.setItem('theme', theme);
  }, [theme]);

  const toggleTheme = () => {
    setTheme((prevTheme) => (prevTheme === 'light' ? 'dark' : 'light'));
  };

  const value = useMemo(
    () => ({
      theme,
      toggleTheme,
      targets,
      molecules,
      isLoading,
      isViewerOpen,
      selectedItem,
      openViewer,
      closeViewer,
      pipelineStatus,
      setPipelineStatus
    }),
    [theme, targets, molecules, isLoading, isViewerOpen, selectedItem, openViewer, closeViewer, pipelineStatus]
  );

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
};