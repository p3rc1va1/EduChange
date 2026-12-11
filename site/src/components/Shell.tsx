import { useEffect } from "react";
import { Link, NavLink, Outlet, useLocation } from "react-router-dom";
import bird from "../assets/phoenix.png";
import { useStore } from "../state/store";

export default function Shell() {
  const { pathname } = useLocation();
  const { state, dispatch, toast, notify } = useStore();
  const role = pathname.startsWith("/teacher") ? "teacher" : pathname.startsWith("/student") ? "student" : null;
  const pending = state.requests.filter((r) => r.status === "pending").length;

  useEffect(() => {
    window.scrollTo(0, 0);
  }, [pathname]);

  const reset = () => {
    if (window.confirm("Reset the demo? Emma's progress, requests and approvals go back to the start.")) {
      dispatch({ type: "reset" });
      notify("Demo reset");
    }
  };

  const RoleLinks = ({ className }: { className: string }) => (
    <div className={className} role="group" aria-label="View as">
      <Link to="/student" aria-current={role === "student"}>Emma</Link>
      <Link to="/teacher" aria-current={role === "teacher"}>Ms Laura</Link>
    </div>
  );

  return (
    <div className="shell" style={{ ["--bird" as string]: `url(${bird})` }}>
      <a href="#main" className="visually-hidden">Skip to content</a>
      <aside className="rail">
        <Link to="/" className="brand" aria-label="Project Phoenix, demo start">
          <img src={bird} alt="" className="brand-mark" />
          <span className="brand-name">
            Phoenix
            <span className="brand-sub">by EduChange</span>
          </span>
        </Link>

        {role && <RoleLinks className="role-switch" />}

        <nav className="nav" aria-label="Main">
          {role === "teacher" ? (
            <>
              <NavLink to="/teacher" end>Class</NavLink>
              <NavLink to="/teacher/content">Content</NavLink>
              <NavLink to="/teacher/requests">
                <span>Requests</span>
                {pending > 0 && <span className="nav-count" aria-label={`${pending} pending`}>{pending}</span>}
              </NavLink>
            </>
          ) : role === "student" ? (
            <>
              <NavLink to="/student" end>Home</NavLink>
              <NavLink to="/student/lesson/l4">Lessons</NavLink>
              <NavLink to="/student/practice/discriminant">Practice</NavLink>
            </>
          ) : (
            <>
              <NavLink to="/student">Student view</NavLink>
              <NavLink to="/teacher">Teacher view</NavLink>
            </>
          )}
        </nav>

        <div className="rail-foot">
          <span>Demo data only. Progress is saved in this browser.</span>
          <button type="button" className="link-btn" onClick={reset}>Reset demo</button>
        </div>
      </aside>

      <main id="main" className="main" tabIndex={-1}>
        {role && <RoleLinks className="mobile-role" />}
        <Outlet />
      </main>

      <div aria-live="polite" className="visually-hidden">{toast}</div>
      {toast && <div className="toast" aria-hidden="true">{toast}</div>}
    </div>
  );
}
