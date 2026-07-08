import React, { createContext, useContext, useState, useEffect } from "react";

// Define the shape of our context data for TypeScript
interface AuthContextType {
  token: string | null;
  isAuthenticated: boolean;
  login: (token: string) => void;
  logout: () => void;
}

// Create the context with a null default value
const AuthContext = createContext<AuthContextType | null>(null);

// The Provider wraps our app and gives all child components access to the state
export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [token, setToken] = useState<string | null>(null);

  // On initial load, check if we already have a token in LocalStorage
  useEffect(() => {
    const storedToken = localStorage.getItem("medai_token");
    if (storedToken) {
      setToken(storedToken);
    }
  }, []);

  const login = (newToken: string) => {
    localStorage.setItem("medai_token", newToken);
    setToken(newToken);
  };

  const logout = () => {
    localStorage.removeItem("medai_token");
    setToken(null);
  };

  return (
    <AuthContext.Provider value={{ token, isAuthenticated: !!token, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
};

// Custom hook to make consuming the context easier in other components
export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth must be used within an AuthProvider");
  }
  return context;
};