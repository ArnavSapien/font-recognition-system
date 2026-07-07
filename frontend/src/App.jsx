import React, { useState } from "react";

export default function App() {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleChange = (event) => {
    const selectedFile = event.target.files?.[0];
    setFile(selectedFile || null);
    setResult(null);
    setError("");
    setPreview(selectedFile ? URL.createObjectURL(selectedFile) : "");
  };

  const handleSubmit = async () => {
    if (!file) {
      setError("Please upload an image.");
      return;
    }

    setLoading(true);
    setError("");
    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://127.0.0.1:8000/predict-font", {
        method: "POST",
        body: formData,
      });
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || "Prediction failed.");
      }
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ minHeight: "100vh", padding: "32px", background: "linear-gradient(135deg, #fefce8, #ecfccb)", fontFamily: "Segoe UI, sans-serif" }}>
      <div style={{ maxWidth: "860px", margin: "0 auto", background: "#fff", padding: "24px", borderRadius: "20px", boxShadow: "0 18px 40px rgba(77, 124, 15, 0.12)" }}>
        <h1>Font Recognition System</h1>
        <p>Upload an image containing text to predict its font style.</p>
        <input type="file" accept="image/*" onChange={handleChange} />

        {preview && <img src={preview} alt="Preview" style={{ marginTop: "18px", maxWidth: "100%", maxHeight: "320px", borderRadius: "12px" }} />}

        <button
          type="button"
          onClick={handleSubmit}
          disabled={loading}
          style={{ marginTop: "18px", padding: "12px 18px", borderRadius: "12px", border: "none", background: "#65a30d", color: "#fff", cursor: "pointer" }}
        >
          {loading ? "Predicting..." : "Predict Font"}
        </button>

        {error && <p style={{ color: "#b91c1c" }}>{error}</p>}

        {result && (
          <div style={{ marginTop: "24px", background: "#f7fee7", padding: "18px", borderRadius: "14px" }}>
            <p><strong>Predicted Font:</strong> {result.predicted_font}</p>
            <p><strong>Confidence:</strong> {result.confidence}%</p>
          </div>
        )}
      </div>
    </div>
  );
}
