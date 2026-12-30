import { useEffect, useState } from "react";
import "./App.css";

const API = "http://127.0.0.1:8001";

function App() {
  const [summary, setSummary] = useState({
    total_deliveries: 0,
    anomalies: 0,
    high_risk: 0,
  });

  const [anomalies, setAnomalies] = useState<any[]>([]);

  useEffect(() => {
    fetch(`${API}/summary`)
      .then((res) => res.json())
      .then(setSummary);

    fetch(`${API}/anomalies`)
      .then((res) => res.json())
      .then(setAnomalies);
  }, []);

  return (
    <main className="dashboard">
      <header>
        <div>
          <h1>HandoverWatch</h1>
          <p>Delivery Truth Engine — Logistics Monitoring</p>
        </div>
        <span className="live">● API Dashboard</span>
      </header>

      <section className="cards">
        <article>
          <p>Total Deliveries</p>
          <h2>{summary.total_deliveries}</h2>
        </article>
        <article>
          <p>ML Anomalies</p>
          <h2>{summary.anomalies}</h2>
        </article>
        <article>
          <p>High Risk</p>
          <h2>{summary.high_risk}</h2>
        </article>
      </section>

      <section className="panel">
        <h2>Suspicious Delivery Events</h2>
        <p className="sub">Records flagged by the Isolation Forest model</p>
        <div className="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Delivery ID</th>
                <th>Status</th>
                <th>Risk Score</th>
                <th>Risk Level</th>
                <th>ML Verdict</th>
              </tr>
            </thead>
            <tbody>
              {anomalies.slice(0, 15).map((item) => (
                <tr key={item.delivery_id}>
                  <td>{item.delivery_id}</td>
                  <td>{item.delivery_status}</td>
                  <td>{item.risk_score}</td>
                  <td>{item.risk_level}</td>
                  <td>
                    <span className="flag">{item.ml_verdict}</span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      <footer>HandoverWatch — Prototype using synthetic delivery data</footer>
    </main>
  );
}

export default App;