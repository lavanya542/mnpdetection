import { useState } from "react";
import "./App.css";

function App() {
  const [phone, setPhone] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleCheck = async () => {
    setResult(null);
    setError("");

    // Validation: phone must be 10 digits
    const cleanedPhone = phone.replace(/\D/g, ""); // remove non-numbers
    if (cleanedPhone.length !== 10) {
      setError("Please enter a valid 10-digit mobile number.");
      return;
    }

    const prefix = cleanedPhone.slice(0, 2);

    setLoading(true);
    try {
    
      const response = await fetch(`https://mnpdetection.onrender.com/mnp?prefix=${prefix}`);

      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError("Cannot connect to backend. Make sure it's running.");
    }
    setLoading(false);
  };

  return (
    <div className="container">
      <h1>MNP Detection</h1>

      <input
        type="text"
        placeholder="Enter 10-digit mobile number"
        value={phone}
        onChange={(e) => setPhone(e.target.value)}
      />

      <button onClick={handleCheck} disabled={loading}>
        {loading ? "Checking..." : "Check MNP"}
      </button>

      {error && <p className="error">{error}</p>}

      {result && (
        <div className="result-box">
          <h2>Result</h2>
          {Object.entries(result).map(([key, value]) => (
            <p key={key}>
              <strong>{key.replace("_", " ")}:</strong> {value}
            </p>
          ))}
        </div>
      )}
    </div>
  );
}

export default App;
