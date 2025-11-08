import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [text, setText] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const analyzeText = async () => {
    if (!text.trim()) return alert("Please enter some text!");

    setLoading(true);
    try {
      const res = await axios.post("http://localhost:5000/api/analyze", { text });
      setResult(res.data);
    } catch (err) {
      alert("Error analyzing sentiment. Please make sure Flask is running.");
    }
    setLoading(false);
  };

  return (
    <div className="app">
      <h1>💬 Sentiment Analyzer</h1>

      <textarea
        rows="5"
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Type something to analyze sentiment..."
      />

      <button onClick={analyzeText} disabled={loading}>
        {loading ? "Analyzing..." : "Analyze"}
      </button>

      {result && (
        <div className="result-card">
          <h2>🧠 Sentiment: <span>{result.sentiment}</span></h2>
          <p><b>Polarity:</b> {result.polarity}</p>
          <p><b>Subjectivity:</b> {result.subjectivity}</p>
          <p><b>Confidence:</b> {result.confidence}%</p>
          <p><b>Detected Emotions:</b> {result.emotions.join(", ")}</p>
          <p><b>Word Count:</b> {result.word_count}</p>

          <h3>📊 Sentence-level Analysis:</h3>
          <ul>
            <li>Total Sentences: {result.analysis_details.sentence_count}</li>
            <li>Average Sentiment: {result.analysis_details.average_sentence_sentiment}</li>
            <li>Positive Sentences: {result.analysis_details.positive_sentences}</li>
            <li>Negative Sentences: {result.analysis_details.negative_sentences}</li>
            <li>Neutral Sentences: {result.analysis_details.neutral_sentences}</li>
          </ul>
        </div>
      )}
    </div>
  );
}

export default App;
