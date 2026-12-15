
import { Bell, Search } from "lucide-react";

function Navbar() {
  return (
    <header className="navbar">
      <div className="navbar-search">
        <Search size={18} />
        <input
          type="text"
          placeholder="Search datasets, analyses..."
        />
      </div>

      <div className="navbar-actions">
        <button className="icon-button" aria-label="Notifications">
          <Bell size={19} />
        </button>

        <div className="navbar-avatar">IP</div>
      </div>
    </header>
  );
}

export default Navbar;
