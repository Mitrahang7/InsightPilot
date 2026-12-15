
import StatusBadge from "../common/StatusBadge";

function RecentActivity({ analyses = [] }) {
  return (
    <section className="card panel">
      <div className="panel-header">
        <h2>Recent analysis activity</h2>
      </div>

      {analyses.length === 0 ? (
        <p className="empty-inline">
          No analyses yet.
        </p>
      ) : (
        <div className="table-wrap">
          <table className="table">
            <thead>
              <tr>
                <th>Question</th>
                <th>Dataset</th>
                <th>Date</th>
                <th>Status</th>
              </tr>
            </thead>

            <tbody>
              {analyses.map((analysis) => (
                <tr key={analysis.id}>
                  <td>{analysis.question}</td>
                  <td>{analysis.dataset}</td>
                  <td>{analysis.date}</td>

                  <td>
                    <StatusBadge status={analysis.status} />
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}

export default RecentActivity;
