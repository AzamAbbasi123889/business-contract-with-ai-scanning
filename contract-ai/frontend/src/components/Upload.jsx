import { useState, useRef } from "react";
import axios from "axios";
import "./Upload.css";

export default function Upload({ onUpload }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [dragActive, setDragActive] = useState(false);
  const fileInputRef = useRef(null);

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);

    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      const droppedFile = e.dataTransfer.files[0];
      if (droppedFile.type === "application/pdf") {
        setFile(droppedFile);
        setError("");
      } else {
        setError("Please upload a PDF file");
      }
    }
  };

  const handleFileChange = (e) => {
    if (e.target.files?.[0]) {
      const selectedFile = e.target.files[0];
      if (selectedFile.type === "application/pdf") {
        setFile(selectedFile);
        setError("");
      } else {
        setError("Please select a PDF file");
        setFile(null);
      }
    }
  };

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!file) {
      setError("Please select a file");
      return;
    }

    setLoading(true);
    setError("");

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await axios.post(
        "http://localhost:8000/upload",
        formData,
        {
          headers: { "Content-Type": "multipart/form-data" },
        }
      );

      onUpload(response.data.contract_id, file.name);
    } catch (err) {
      setError(
        err.response?.data?.detail || "Upload failed. Please try again."
      );
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="upload-container">
      <div className="upload-card">
        <div className="upload-header">
          <h1>📄 Upload Your Contract</h1>
          <p>
            Upload a PDF contract to analyze it with AI-powered insights
          </p>
        </div>

        <form onSubmit={handleUpload} className="upload-form">
          <div
            className={`upload-area ${dragActive ? "active" : ""} ${
              file ? "has-file" : ""
            }`}
            onDragEnter={handleDrag}
            onDragLeave={handleDrag}
            onDragOver={handleDrag}
            onDrop={handleDrop}
            onClick={() => !file && fileInputRef.current?.click()}
          >
            {file ? (
              <div className="file-selected">
                <div className="file-icon">✓</div>
                <p className="file-name">{file.name}</p>
                <p className="file-size">
                  {(file.size / 1024 / 1024).toFixed(2)} MB
                </p>
                <button
                  type="button"
                  className="change-file-btn"
                  onClick={() => setFile(null)}
                >
                  Choose Different File
                </button>
              </div>
            ) : (
              <>
                <div className="upload-icon">📁</div>
                <p className="upload-text">
                  <strong>Drag and drop your PDF here</strong>
                </p>
                <p className="upload-subtext">or click to select a file</p>
                <input
                  ref={fileInputRef}
                  type="file"
                  accept=".pdf"
                  onChange={handleFileChange}
                  className="file-input"
                />
              </>
            )}
          </div>

          {error && <div className="error-message">❌ {error}</div>}

          <button
            type="submit"
            disabled={!file || loading}
            className="submit-btn"
          >
            {loading ? (
              <>
                <span className="spinner"></span> Processing...
              </>
            ) : (
              "Analyze Contract"
            )}
          </button>
        </form>

        <div className="features">
          <h3>✨ What You Can Do</h3>
          <div className="features-grid">
            <div className="feature-item">
              <span className="feature-icon">🔍</span>
              <span>Ask Questions</span>
            </div>
            <div className="feature-item">
              <span className="feature-icon">⚠️</span>
              <span>Identify Risks</span>
            </div>
            <div className="feature-item">
              <span className="feature-icon">💡</span>
              <span>Get Recommendations</span>
            </div>
            <div className="feature-item">
              <span className="feature-icon">⚡</span>
              <span>Instant Analysis</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
