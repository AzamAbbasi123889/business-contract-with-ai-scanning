import { useState, useRef, useEffect } from "react";
import axios from "axios";
import "./Chat.css";

export default function Chat({ contractId, contractName }) {
  const [messages, setMessages] = useState([
    {
      id: 1,
      type: "assistant",
      content:
        "Hello! I've analyzed your contract. What would you like to know about it?",
      timestamp: new Date(),
    },
  ]);
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  useEffect(() => {
    inputRef.current?.focus();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!query.trim() || loading) return;

    const userMessage = {
      id: Date.now(),
      type: "user",
      content: query,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setQuery("");
    setLoading(true);
    setError("");

    try {
      const response = await axios.get("http://localhost:8000/analyze", {
        params: {
          query: userMessage.content,
          contract_id: contractId,
        },
        responseType: "stream",
      });

      let assistantMessage = {
        id: Date.now() + 1,
        type: "assistant",
        content: "",
        timestamp: new Date(),
        chunks: [],
      };

      const reader = response.data.getReader();
      const decoder = new TextDecoder();
      let isStreamDone = false;

      while (!isStreamDone) {
        const { done, value } = await reader.read();
        if (done) {
          isStreamDone = true;
          break;
        }

        const chunk = decoder.decode(value, { stream: true });
        assistantMessage.content += chunk;
        assistantMessage.chunks.push(chunk);

        setMessages((prev) => {
          const updated = [...prev];
          const lastMsg = updated[updated.length - 1];
          if (lastMsg.id === assistantMessage.id) {
            updated[updated.length - 1] = { ...assistantMessage };
          }
          return updated;
        });
      }
    } catch (err) {
      const errorMsg = {
        id: Date.now() + 1,
        type: "error",
        content: err.response?.data?.detail || "Failed to analyze. Try again.",
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, errorMsg]);
      setError(err.message);
    } finally {
      setLoading(false);
      inputRef.current?.focus();
    }
  };

  const getRiskLevel = (content) => {
    if (content.includes("RISK LEVEL: High"))
      return { level: "HIGH", color: "red" };
    if (content.includes("RISK LEVEL: Medium"))
      return { level: "MEDIUM", color: "orange" };
    if (content.includes("RISK LEVEL: Low"))
      return { level: "LOW", color: "green" };
    return null;
  };

  const parseMessageContent = (content) => {
    const riskMatch = content.match(/RISK LEVEL:\s*(Low|Medium|High)/);
    if (riskMatch) {
      const parts = content.split(/\n(?=ANSWER:|RISK LEVEL:|RECOMMENDATION:)/);
      return (
        <div className="structured-response">
          {parts.map((part, idx) => {
            if (part.startsWith("ANSWER:")) {
              return (
                <div key={idx} className="response-section answer">
                  <h4>📝 Answer</h4>
                  <p>{part.replace("ANSWER:", "").trim()}</p>
                </div>
              );
            }
            if (part.startsWith("RISK LEVEL:")) {
              const levelMatch = part.match(/(Low|Medium|High)/);
              const riskColor =
                levelMatch?.[1] === "High"
                  ? "high"
                  : levelMatch?.[1] === "Medium"
                    ? "medium"
                    : "low";
              return (
                <div key={idx} className="response-section risk">
                  <h4>⚠️ Risk Level</h4>
                  <span className={`risk-badge ${riskColor}`}>
                    {levelMatch?.[1] || "Unknown"}
                  </span>
                </div>
              );
            }
            if (part.startsWith("RECOMMENDATION:")) {
              return (
                <div key={idx} className="response-section recommendation">
                  <h4>💡 Recommendation</h4>
                  <p>{part.replace("RECOMMENDATION:", "").trim()}</p>
                </div>
              );
            }
            return null;
          })}
        </div>
      );
    }

    return <p>{content}</p>;
  };

  return (
    <div className="chat-container">
      <div className="chat-header">
        <div className="header-content">
          <h2>💬 Contract Analysis</h2>
          <p className="contract-info">📄 {contractName}</p>
        </div>
      </div>

      <div className="messages-container">
        {messages.map((msg) => (
          <div key={msg.id} className={`message ${msg.type}`}>
            <div className={`message-avatar ${msg.type}`}>
              {msg.type === "user" ? "👤" : msg.type === "error" ? "❌" : "🤖"}
            </div>
            <div className="message-content">
              {msg.type === "assistant"
                ? parseMessageContent(msg.content)
                : msg.content}
            </div>
            <div className="message-time">
              {msg.timestamp.toLocaleTimeString([], {
                hour: "2-digit",
                minute: "2-digit",
              })}
            </div>
          </div>
        ))}
        {loading && (
          <div className="message assistant">
            <div className="message-avatar assistant">🤖</div>
            <div className="message-content">
              <div className="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <form onSubmit={handleSubmit} className="input-form">
        <div className="input-wrapper">
          <input
            ref={inputRef}
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Ask a question about your contract..."
            disabled={loading}
            className="query-input"
          />
          <button
            type="submit"
            disabled={!query.trim() || loading}
            className="send-btn"
          >
            {loading ? "..." : "→"}
          </button>
        </div>
      </form>

      {error && <div className="error-bar">⚠️ {error}</div>}
    </div>
  );
}
