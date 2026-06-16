import React, { useState } from 'react';
import { createRoot } from 'react-dom/client';
import './styles.css';

function App() {
  const [message, setMessage] = useState('Investigate checkout-api 500 errors, correlate Sentry stack trace with GitHub, and recommend next action.');
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  async function askCopilot() {
    setLoading(true);
    const endpoint = 'http://localhost:8080/copilot/ask';
    const response = await fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-User': 'sre-user' },
      body: JSON.stringify({ message, service: 'checkout-api' }),
    });
    setResult(await response.json());
    setLoading(false);
  }

  return (
    <main className="page">
      <section className="hero">
        <h1>SRE Copilot</h1>
        <p>Enterprise multi-agent MCP platform for incident triage, GitOps correlation, Sentry debugging, and governed remediation.</p>
      </section>

      <section className="panel">
        <h2>Incident Request</h2>
        <textarea value={message} onChange={(e) => setMessage(e.target.value)} />
        <button onClick={askCopilot} disabled={loading}>{loading ? 'Investigating...' : 'Ask Copilot'}</button>
      </section>

      {result && (
        <section className="panel">
          <h2>Copilot Summary</h2>
          <p>{result.summary}</p>
          <h3>Approval Required: {String(result.approval_required)}</h3>
          <h3>Evidence</h3>
          <div className="cards">
            {(result.evidence || []).map((item: any, idx: number) => (
              <div className="card" key={idx}>
                <strong>{item.source}</strong>
                <p>{item.summary}</p>
                <pre>{JSON.stringify(item.data, null, 2)}</pre>
              </div>
            ))}
          </div>
          <h3>Recommended Actions</h3>
          <pre>{JSON.stringify(result.recommended_actions, null, 2)}</pre>
          <h3>RCA Draft</h3>
          <pre>{JSON.stringify(result.rca_draft, null, 2)}</pre>
        </section>
      )}
    </main>
  );
}

createRoot(document.getElementById('root')!).render(<App />);
