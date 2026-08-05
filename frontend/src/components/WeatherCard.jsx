function WeatherCard({ data }) {
  if (!data) return null;

  const iconUrl = `https://openweathermap.org/img/wn/${data.icon}@4x.png`;

  return (
    <div className="weather-card">
      <div className="weather-card-header">
        <h2>{data.city}, {data.country}</h2>
        <img src={iconUrl} alt={data.description} className="weather-icon" />
      </div>

      <p className="weather-temp">{Math.round(data.temperature)}°C</p>
      <p className="weather-condition">{data.description}</p>

      <div className="weather-details">
        <div className="weather-detail-item">
          <span className="label">Humidity</span>
          <span className="value">{data.humidity}%</span>
        </div>
        <div className="weather-detail-item">
          <span className="label">Wind Speed</span>
          <span className="value">{data.wind_speed} m/s</span>
        </div>
        <div className="weather-detail-item">
          <span className="label">Condition</span>
          <span className="value">{data.condition}</span>
        </div>
      </div>
    </div>
  );
}

export default WeatherCard;