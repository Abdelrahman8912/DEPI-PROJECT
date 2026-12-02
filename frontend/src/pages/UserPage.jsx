import ChatWindow from "../components/ChatWindow.jsx";

export default function UserPage() {
  return (
    <div className="page">
      <header>
        <h1>SouqSmart</h1>
        <span>Smart shopping assistant</span>
      </header>
      <p className="notice">
        Prices come from a catalog snapshot and are not live. Please check the store before buying.
      </p>
      <ChatWindow />
    </div>
  );
}
