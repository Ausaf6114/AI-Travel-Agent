import { useState } from "react";
import axios from "axios";
import ReactMarkdown from "react-markdown";
import "./App.css";

const API_URL = import.meta.env.VITE_API_URL;

function App() {
  const [destination, setDestination] = useState("");
  const [budget, setBudget] = useState("");
  const [days, setDays] = useState("");
  const [interests, setInterests] = useState("");
  const [travelStyle, setTravelStyle] = useState("");

  const [message, setMessage] = useState("");
  const [itinerary, setItinerary] = useState("");
  const [loading, setLoading] = useState(false);

  const createTrip = async (event) => {
    event.preventDefault();

    setLoading(true);
    setMessage("");
    setItinerary("");

    try {
      // Step 1: Create and save the trip
      const tripResponse = await axios.post(`${API_URL}/trips/`, {
        destination,
        budget: Number(budget),
        days: Number(days),
        interests,
        travel_style: travelStyle,
      });

      // Get the ID of the newly created trip
      const tripId = tripResponse.data.id;

      setMessage("Trip created! AI is now planning your itinerary...");

      // Step 2: Ask AI to generate itinerary for this trip
      const itineraryResponse = await axios.post(
        `${API_URL}/trips/${tripId}/itinerary`
      );

      // Save AI response in React state
      setItinerary(itineraryResponse.data.itinerary);

      setMessage("Your AI travel itinerary is ready! ✈️");

      // Clear form
      setDestination("");
      setBudget("");
      setDays("");
      setInterests("");
      setTravelStyle("");

    } catch (error) {
      console.error(error);
      setMessage("Could not generate the trip itinerary.");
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
          Tell us where you want to go, your budget, and how you like to travel.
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

          <label>
            Interests
            <input
              type="text"
              placeholder="e.g. beaches, food, adventure"
              value={interests}
              onChange={(event) => setInterests(event.target.value)}
            />
          </label>

          <label>
            Travel Style
            <select
              value={travelStyle}
              onChange={(event) => setTravelStyle(event.target.value)}
            >
              <option value="">Select your travel style</option>
              <option value="budget">Budget</option>
              <option value="backpacking">Backpacking</option>
              <option value="relaxed">Relaxed</option>
              <option value="luxury">Luxury</option>
            </select>
          </label>

          <button type="submit" disabled={loading}>
            {loading ? "AI is planning..." : "Generate Trip →"}
          </button>
        </form>

        {message && <p className="message">{message}</p>}

        {itinerary && (
          <section className="itinerary">
            <h2>Your AI Travel Plan ✈️</h2>

            <div className="itinerary-content">
               <ReactMarkdown>{itinerary}</ReactMarkdown>
            </div>
          </section>
        )}
      </section>
    </main>
  );
}

export default App;