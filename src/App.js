import React, { useState } from 'react';
import './App.css';

function App() {
  const [text, setText] = useState('');
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(null);
    setResult(null);

    try {
      const response = await fetch('http://127.0.0.1:5000/api/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text }),
      });

      const data = await response.json();

      if (response.ok) {
        setResult(data);
      } else {
        setError(data.error || 'Something went wrong');
      }
    } catch (err) {
      setError('Server not reachable. Please start your Flask backend.');
    }
  };

  return (
    <div className="App">
      <h1>💬 Sentiment Analyzer</h1>
      <form onSubmit={handleSubmit}>
        <textarea
          rows="5"
          cols="50"
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Type something to analyze sentiment..."
        />
        <br />
        <button type="submit">Analyze</button>
      </form>

      {error && <p style={{ color: 'red' }}>{error}</p>}
      {result && (
        <div style={{ marginTop: '20px' }}>
          <h2>Sentiment: {result.sentiment}</h2>
          <p>Polarity: {result.polarity}</p>
          <p>Subjectivity: {result.subjectivity}</p>
          <p>Emotions: {result.emotions.join(', ')}</p>
        </div>
      )}
    </div>
  );
}

export default App;
