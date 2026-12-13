import keycloak from "./auth/keycloak";
import Dashboard from "./pages/Dashboard";

export default function App() {
  if (!keycloak.authenticated) {
    return (
      <main>
        <h1>Meanwhile</h1>
        <p>Connect with your communities.</p>
        <button onClick={() => keycloak.login()}>
          Login
        </button>
      </main>
    );
  }

  return <Dashboard />;
}