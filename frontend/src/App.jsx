import { useState } from "react";
import axios from "axios";
import "./App.css";

const API_URL = import.meta.env.VITE_API_URL;

function App() {
  const [destination, setDestination] = useState("");
  const [budget, setBudget] = useState("");
  const [days, setDays] = useState("");

  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const createTrip = async (event) => {
    event.preventDefault();

    setLoading(true);
    setMessage("");

    try {
      const response = await axios.post(`${API_URL}/trips/`, {
        destination,
        budget: Number(budget),
        days: Number(days),
      });

      setMessage(
        `Trip created: ${response.data.destination} — ₹${response.data.budget} — ${response.data.days} days`
      );

      setDestination("");
      setBudget("");
      setDays("");
    } catch (error) {
      console.error(error);
      setMessage("Could not create the trip.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="app">
      <section className="hero">
        <p className="eyebrow">AI TRAVEL AGENT</p>

        <h1>
          Plan your next
          <span> adventure.</span>
        </h1>

        <p className="subtitle">
          Tell us where you want to go, your budget, and how much time you
          have.
        </p>

        <form onSubmit={createTrip} className="trip-form">
          <label>
            Destination
            <input
              type="text"
              placeholder="e.g. Bali"
              value={destination}
              onChange={(event) => setDestination(event.target.value)}
              required
            />
          </label>

          <div className="row">
            <label>
              Budget
              <input
                type="number"
                placeholder="₹ 50,000"
                value={budget}
                onChange={(event) => setBudget(event.target.value)}
                min="1"
                required
              />
            </label>

            <label>
              Days
              <input
                type="number"
                placeholder="5"
                value={days}
                onChange={(event) => setDays(event.target.value)}
                min="1"
                required
              />
            </label>
          </div>

          <button type="submit" disabled={loading}>
            {loading ? "Creating..." : "Generate Trip →"}
          </button>
        </form>

        {message && <p className="message">{message}</p>}
      </section>
    </main>
  );
}

export default App;