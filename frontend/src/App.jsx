
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";

import MainLayout from "./components/layout/MainLayout";
import Dashboard from "./pages/Dashboard";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<MainLayout />}>
          <Route path="/" element={<Dashboard />} />

          {/* Temporary routes for navigation */}
          <Route
            path="/datasets"
            element={<div>Dataset Management – Coming next</div>}
          />

          <Route
            path="/analysis"
            element={<div>AI Analysis – Coming later</div>}
          />
        </Route>

        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
