
function EmptyState({ icon: Icon, title, description, action }) {
  return (
    <section className="card empty-state">
      {Icon && (
        <div className="empty-icon">
          <Icon size={26} aria-hidden="true" />
        </div>
      )}

      <h2>{title}</h2>

      <p>{description}</p>

      {action}
    </section>
  );
}

export default EmptyState;
