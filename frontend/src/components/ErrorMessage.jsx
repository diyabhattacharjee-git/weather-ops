function ErrorMessage({ message }) {
  if (!message) return null;

  return (
    <div className="error-message">
      <span>⚠️ {message}</span>
    </div>
  );
}

export default ErrorMessage;