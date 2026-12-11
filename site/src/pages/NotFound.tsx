import { Link } from "react-router-dom";

export default function NotFound() {
  return (
    <div className="page">
      <h1>This page doesn’t exist</h1>
      <p className="muted">The link may be old. Start again from the demo home.</p>
      <Link to="/" className="btn btn-primary" style={{ alignSelf: "flex-start" }}>Go to demo home</Link>
    </div>
  );
}
