import { useEffect, useMemo, useState } from 'react';

function Workouts() {
  const [workouts, setWorkouts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const apiBaseUrl = useMemo(() => {
    const codespaceName = process.env.REACT_APP_CODESPACE_NAME;
    return codespaceName
      ? `https://${codespaceName}-8000.app.github.dev/api/workouts/`
      : 'http://localhost:8000/api/workouts/';
  }, []);

  useEffect(() => {
    const controller = new AbortController();

    async function loadWorkouts() {
      try {
        console.log('Workouts API endpoint:', apiBaseUrl);
        const response = await fetch(apiBaseUrl, {
          signal: controller.signal,
        });

        if (!response.ok) {
          throw new Error(`HTTP ${response.status}`);
        }

        const data = await response.json();
        console.log('Workouts API response:', data);
        setWorkouts(Array.isArray(data) ? data : data.results || []);
      } catch (err) {
        if (err.name !== 'AbortError') {
          setError('Failed to load workouts.');
        }
      } finally {
        setLoading(false);
      }
    }

    loadWorkouts();

    return () => controller.abort();
  }, [apiBaseUrl]);

  return (
    <div className="card shadow-sm">
      <div className="card-body">
        <h2 className="h4 mb-3">Workouts</h2>
        {loading && <p className="text-muted mb-0">Loading...</p>}
        {error && <p className="text-danger mb-0">{error}</p>}
        {!loading && !error && (
          <div className="table-responsive">
            <table className="table table-striped mb-0">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>User</th>
                  <th>Title</th>
                  <th>Intensity</th>
                  <th>Duration (min)</th>
                  <th>Recommendation</th>
                </tr>
              </thead>
              <tbody>
                {workouts.map((item) => (
                  <tr key={item.id}>
                    <td>{item.id}</td>
                    <td>{item.user}</td>
                    <td>{item.title}</td>
                    <td>{item.intensity}</td>
                    <td>{item.duration_minutes}</td>
                    <td>{item.recommendation}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}

export default Workouts;
