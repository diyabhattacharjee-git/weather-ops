import { useState } from "react";
import SearchBar from "../components/SearchBar";
import WeatherCard from "../components/WeatherCard";
import Loader from "../components/Loader";
import ErrorMessage from "../components/ErrorMessage";
import { fetchWeather } from "../services/api";

function Home() {
  const [weatherData, setWeatherData] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSearch = async (city) => {
    setIsLoading(true);
    setError(null);
    setWeatherData(null);

    try {
      const data = await fetchWeather(city);
      setWeatherData(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <main className="home">
      <h1 className="home-title">Check the Weather, Anywhere</h1>
      <SearchBar onSearch={handleSearch} isLoading={isLoading} />

      {isLoading && <Loader />}
      {error && !isLoading && <ErrorMessage message={error} />}
      {weatherData && !isLoading && !error && <WeatherCard data={weatherData} />}
    </main>
  );
}

export default Home;