
function StatCard({ title, value, note, icon: Icon }) {
  return (
    <article className="card stat-card">
      <div className="stat-top">
        <span>{title}</span>

        {Icon && <Icon size={19} aria-hidden="true" />}
      </div>

      <div className="stat-value">
        {Number(value || 0).toLocaleString()}
      </div>

      <p className="stat-note">{note}</p>
    </article>
  );
}

export default StatCard;
