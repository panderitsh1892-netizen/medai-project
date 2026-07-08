import { BrowserRouter, Routes, Route } from "react-router-dom";
import MainLayout from "./layouts/MainLayout";
import Home from "./pages/Home";
import Login from "./pages/Login";

export default function App() {
  return (
    // BrowserRouter enables client-side routing based on the browser's URL
    <BrowserRouter>
      <Routes>
        {/* The MainLayout acts as a shell. All routes nested inside it will render inside its <Outlet /> */}
        <Route element={<MainLayout />}>
          <Route path="/" element={<Home />} />
          <Route path="/login" element={<Login />} />
          {/* We will add /dashboard, /chat, etc. here in future phases */}
        </Route>
      </Routes>
    </BrowserRouter>
  );
}