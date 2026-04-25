import { useState } from "react";

export default function ChatPanel({ formData, setFormData }) {
  const [message, setMessage] = useState("");
  const [chat, setChat] = useState([]);
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!message) return;

    // ✅ keep user message
    const userMsg = { type: "user", text: message };
    setChat(prev => [...prev, userMsg]);

    setLoading(true);

    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          message,
          current_form: formData // ✅ unchanged
        })
      });

      const data = await res.json();

      // ✅ update form (unchanged logic)
      if (data.form) {
        setFormData(prev => ({
          ...prev,
          ...data.form
        }));
      }

      // ✅ show AI response
      const botMsg = { type: "bot", text: data.message || "Updated" };
      setChat(prev => [...prev, botMsg]);

    } catch (err) {
      setChat(prev => [...prev, { type: "bot", text: "Server error" }]);
    }

    setMessage("");
    setLoading(false);
  };

  return (
    <div style={{ display: "flex", flexDirection: "column", height: "100%" }}>
      
      <h2>AI Assistant</h2>

      {/* ✅ CHAT HISTORY (replaces placeholder) */}
      <div style={{
        flex: 1,
        border: "1px solid #ddd",
        borderRadius: "10px",
        padding: "10px",
        marginBottom: "10px",
        background: "#fff",
        overflowY: "auto"
      }}>
        {chat.length === 0 && (
          <p style={{ color: "#999" }}>Chat will appear here...</p>
        )}

        {chat.map((msg, i) => (
          <div key={i} style={{
            textAlign: msg.type === "user" ? "right" : "left",
            marginBottom: "8px"
          }}>
            <span style={{
              display: "inline-block",
              padding: "8px 12px",
              borderRadius: "12px",
              background: msg.type === "user" ? "#4f46e5" : "#e5e7eb",
              color: msg.type === "user" ? "#fff" : "#000"
            }}>
              {msg.text}
            </span>
          </div>
        ))}

        {loading && <p style={{ color: "#666" }}>🤖 Thinking...</p>}
      </div>

      <textarea
        placeholder="Type your message..."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        style={{
          padding: "10px",
          borderRadius: "8px",
          border: "1px solid #ddd"
        }}
      />

      <button
        onClick={sendMessage}
        disabled={loading}
        style={{
          marginTop: "10px",
          padding: "10px",
          borderRadius: "8px",
          background: "#4f46e5",
          color: "#fff",
          border: "none",
          cursor: "pointer",
          opacity: loading ? 0.6 : 1
        }}
      >
        Send
      </button>
    </div>
  );
}