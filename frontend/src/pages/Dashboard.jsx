
import { useNavigate } from "react-router-dom";

import {
  Database,
  ChartNoAxesCombined,
  MessageSquare,
  TrendingUp,
  Upload,
  Sparkles,
} from "lucide-react";

import PageHeader from "../components/common/PageHeader";
import Button from "../components/common/Button";
import EmptyState from "../components/common/EmptyState";

import StatCard from "../components/dashboard/StatCard";
import RecentDatasets from "../components/dashboard/RecentDatasets";
import RecentActivity from "../components/dashboard/RecentActivity";

function Dashboard() {
  const navigate = useNavigate();

  // Temporary data.
  // These values will later come from the FastAPI backend.

  const datasets = [];
  const analyses = [];

  const totals = {
    analyses: 0,
    queries: 0,
    insights: 0,
  };

  const hasData = datasets.length > 0;

  // Dashboard statistics
  const stats = [
    {
      title: "Total Datasets",
      value: datasets.length,
      note: "Uploaded datasets",
      icon: Database,
    },
    {
      title: "Total Analyses",
      value: totals.analyses,
      note: "Analysis sessions",
      icon: ChartNoAxesCombined,
    },
    {
      title: "AI Queries",
      value: totals.queries,
      note: "Questions processed",
      icon: MessageSquare,
    },
    {
      title: "Insights Generated",
      value: totals.insights,
      note: "Analytical findings",
      icon: TrendingUp,
    },
  ];

  // Navigation actions
  const uploadButton = (
    <Button
      icon={Upload}
      onClick={() => navigate("/datasets")}
    >
      Upload dataset
    </Button>
  );

  const dashboardActions = hasData ? (
    <>
      <Button
        variant="secondary"
        icon={Sparkles}
        onClick={() => navigate("/analysis")}
      >
        Start new analysis
      </Button>

      {uploadButton}
    </>
  ) : null;

  return (
    <div className="dashboard">
      <PageHeader
        title="Dashboard"
        subtitle="Welcome to InsightPilot. Your data analysis workspace."
        actions={dashboardActions}
      />

      {!hasData ? (
        <EmptyState
          icon={Database}
          title="Upload your first dataset"
          description="Add a CSV or Excel file to start asking questions about your data in plain language."
          action={uploadButton}
        />
      ) : (
        <>
          <section className="stats-grid">
            {stats.map((stat) => (
              <StatCard
                key={stat.title}
                {...stat}
              />
            ))}
          </section>

          <section className="dashboard-grid">
            <RecentDatasets datasets={datasets} />

            <RecentActivity analyses={analyses} />
          </section>
        </>
      )}
    </div>
  );
}

export default Dashboard;
