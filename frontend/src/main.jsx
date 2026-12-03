// Two pages in one app, chosen by the address:
//   http://localhost:5173/          -> the shopper's chat
//   http://localhost:5173/#/admin   -> the admin dashboard (password protected)
import { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import IndexPage from "./pages/IndexPage.jsx";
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

  if (hash === "#/admin") return <AdminPage />;
  if (hash === "#/chat") return <UserPage />;
  return <IndexPage />;
}

createRoot(document.getElementById("root")).render(<App />);
