import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [trips, setTrips] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/trips/")
      .then((response) => {
        setTrips(response.data);
      })
      .catch((error) => {
        console.error(error);
        setError("Could not connect to the backend.");
      });
  }, []);

  return (
    <div>
      <h1>AI Travel Agent</h1>

      <h2>Saved Trips</h2>

      {error && <p>{error}</p>}

      {trips.map((trip) => (
        <div key={trip.id}>
          <p>
            <strong>{trip.destination}</strong>
            {" — "}
            ₹{trip.budget} — {trip.days} days
          </p>
        </div>
      ))}
    </div>
  );
}

export default App;