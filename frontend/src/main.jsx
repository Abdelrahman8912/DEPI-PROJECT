// Two pages in one app, chosen by the address:
//   http://localhost:5173/          -> the shopper's chat
//   http://localhost:5173/#/admin   -> the admin dashboard (password protected)
import { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import UserPage from "./pages/UserPage.jsx";
import AdminPage from "./pages/AdminPage.jsx";
import "./styles/app.css";

function App() {
  const [hash, setHash] = useState(window.location.hash);

  useEffect(() => {
    const onChange = () => setHash(window.location.hash);
    window.addEventListener("hashchange", onChange);
    return () => window.removeEventListener("hashchange", onChange);
  }, []);

  return hash === "#/admin" ? <AdminPage /> : <UserPage />;
}

createRoot(document.getElementById("root")).render(<App />);
