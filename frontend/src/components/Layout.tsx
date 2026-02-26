import { Outlet, NavLink } from "react-router-dom";

export function Layout() {
  return (
    <>
      <header className="app-header">
        <h1>Kepler Financial Research</h1>
        <nav>
          <NavLink to="/search">Search</NavLink>
          <NavLink to="/chat">Chat</NavLink>
        </nav>
      </header>
      <main className="app-main">
        <Outlet />
      </main>
    </>
  );
}
