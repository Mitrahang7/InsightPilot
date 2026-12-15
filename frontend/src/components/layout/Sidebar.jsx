
import { NavLink } from "react-router-dom";
import {
  LayoutDashboard,
  Database,
  MessageSquare,
  FileText,
  Settings,
  ChartNoAxesCombined,
} from "lucide-react";

function Sidebar() {
  const navigation = [
    {
      name: "Dashboard",
      path: "/",
      icon: LayoutDashboard,
    },
    {
      name: "Datasets",
      path: "/datasets",
      icon: Database,
    },
    {
      name: "AI Analysis",
      path: "/analysis",
      icon: MessageSquare,
    },
    {
      name: "Reports",
      path: "/reports",
      icon: FileText,
    },
  ];

  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <div className="brand-icon">
          <ChartNoAxesCombined size={22} />
        </div>

        <span>InsightPilot</span>
      </div>

      <div className="sidebar-section">
        <p className="sidebar-label">WORKSPACE</p>

        <nav className="sidebar-nav">
          {navigation.map((item) => {
            const Icon = item.icon;

            return (
              <NavLink
                key={item.name}
                to={item.path}
                end={item.path === "/"}
                className={({ isActive }) =>
                  isActive ? "nav-link active" : "nav-link"
                }
              >
                <Icon size={19} />
                <span>{item.name}</span>
              </NavLink>
            );
          })}
        </nav>
      </div>

      <div className="sidebar-bottom">
        <NavLink to="/settings" className="nav-link">
          <Settings size={19} />
          <span>Settings</span>
        </NavLink>

        <div className="sidebar-user">
          <div className="user-avatar">IP</div>

          <div className="user-info">
            <strong>My Workspace</strong>
            <span>Personal account</span>
          </div>
        </div>
      </div>
    </aside>
  );
}

export default Sidebar;
