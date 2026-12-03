import ChatWindow from "../components/ChatWindow.jsx";
import AppHeader from "../components/AppHeader.jsx";

export default function UserPage() {
  return (
    <div className="page">
      <AppHeader active="chat" subtitle="Smart shopping assistant" />
      <p className="notice">
        Prices come from a catalog snapshot and are not live. Please check the store before buying.
      </p>
      <ChatWindow />
    </div>
  );
}
