import { useEffect, useState } from "react";
import keycloak from "../auth/keycloak";
import { getCommunities, type Community } from "../api/community";

export default function Dashboard() {
  const [communities, setCommunities] = useState<Community[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    getCommunities()
      .then(setCommunities)
      .catch((error) => setError(error.message));
  }, []);

  return (
    <main>
      <header>
        <h1>Meanwhile</h1>
        <div>
          <span>{keycloak.tokenParsed?.preferred_username as string}</span>
          <button onClick={() => keycloak.logout()}>
            Logout
          </button>
        </div>
      </header>

      <section>
        <h2>Communities</h2>

        {error && <p>{error}</p>}

        {communities.map((community) => (
          <article key={community.id}>
            <h3>{community.name}</h3>
            <p>{community.description}</p>
          </article>
        ))}
      </section>
    </main>
  );
}