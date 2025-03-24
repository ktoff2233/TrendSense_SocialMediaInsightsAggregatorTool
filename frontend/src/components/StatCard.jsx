
function StatCard({ title, value, change }) {
  const growth = value !== 0 ? ((change / value) * 100).toFixed(2) : 0;
  const growthSymbol = change >= 0 ? "↑" : "↓";

  return (
    <div className="stat-card">
      <span>{title}</span>
      <h3>{value.toLocaleString()}</h3>
      <span className="growth">
        {change.toLocaleString()} {growthSymbol} {Math.abs(growth)}%
      </span>
    </div>
  );
}
export default StatCard;