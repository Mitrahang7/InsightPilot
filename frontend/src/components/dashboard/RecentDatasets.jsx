
import { Link } from "react-router-dom";

function RecentDatasets({ datasets = [] }) {
  return (
    <section className="card panel">
      <div className="panel-header">
        <h2>Recent datasets</h2>

        <Link to="/datasets" className="link-action">
          View all
        </Link>
      </div>

      {datasets.length === 0 ? (
        <p className="empty-inline">
          No datasets yet.
        </p>
      ) : (
        <div className="table-wrap">
          <table className="table">
            <thead>
              <tr>
                <th>Name</th>
                <th>Format</th>
                <th>Rows</th>
                <th>Columns</th>
                <th>Uploaded</th>
                <th>Action</th>
              </tr>
            </thead>

            <tbody>
              {datasets.map((dataset) => (
                <tr key={dataset.id}>
                  <td>{dataset.name}</td>
                  <td>{dataset.format}</td>
                  <td>
                    {Number(dataset.rows || 0).toLocaleString()}
                  </td>
                  <td>{dataset.columns}</td>
                  <td>{dataset.uploadedAt}</td>

                  <td>
                    <Link
                      to={`/datasets/${dataset.id}`}
                      className="link-action"
                    >
                      View
                    </Link>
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

export default RecentDatasets;
