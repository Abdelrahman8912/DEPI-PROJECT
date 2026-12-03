import { useEffect, useState } from "react";
import { fetchAnalytics } from "../api.js";
import AppHeader from "../components/AppHeader.jsx";
import Dashboard from "../components/Dashboard.jsx";

export default function AdminPage() {
  // The password is kept only for this browser tab (sessionStorage), never in the code.
  const [password, setPassword] = useState(sessionStorage.getItem("adminPassword") || "");
  const [typedPassword, setTypedPassword] = useState("");
  const [data, setData] = useState(null);
  const [error, setError] = useState("");

  async function load(passwordToUse) {
    setError("");
    try {
      setData(await fetchAnalytics(passwordToUse));
      sessionStorage.setItem("adminPassword", passwordToUse);
      setPassword(passwordToUse);
    } catch (problem) {
      setData(null);
      setPassword("");
      sessionStorage.removeItem("adminPassword");
      setError(problem.message);
    }
  }

  useEffect(() => {
    if (password) load(password);
  }, []);

  function logout() {
    sessionStorage.removeItem("adminPassword");
    setPassword("");
    setData(null);
  }

  return (
    <div className="page wide">
      <AppHeader active="dashboard" title="SouqSmart Admin" />

      {!data && (
        <form className="login" onSubmit={(event) => { event.preventDefault(); load(typedPassword); }}>
          <h2>Admin login</h2>
          <input
            type="password"
            value={typedPassword}
            onChange={(event) => setTypedPassword(event.target.value)}
            placeholder="Admin password"
          />
          <button type="submit" disabled={!typedPassword}>Log in</button>
          {error && <p className="error">{error}</p>}
        </form>
      )}

      {data && (
        <>
          <div className="toolbar">
            <button onClick={() => load(password)}>Refresh</button>
            <button className="secondary" onClick={logout}>Log out</button>
          </div>
          <Dashboard data={data} />
        </>
      )}
    </div>
  );
}
