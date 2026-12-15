
const TONES = {
  completed: "success",
  running: "warning",
  retrying: "warning",
  failed: "error",
  waiting: "neutral",
};

function StatusBadge({ status = "waiting" }) {
  const normalizedStatus = String(status).toLowerCase();
  const tone = TONES[normalizedStatus] ?? "neutral";

  return (
    <span
      className={`badge badge-${tone}`}
      role="status"
    >
      {status}
    </span>
  );
}

export default StatusBadge;
