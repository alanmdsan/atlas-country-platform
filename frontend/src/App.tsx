import { useEffect, useState } from "react";
import CountryCard from "./components/CountryCard";
import type { Country, Pagination } from "./types/country";
import "./App.css";

function App() {
  const [countries, setCountries] = useState<Country[]>([]);
  const [pagination, setPagination] = useState<Pagination | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [search, setSearch] = useState("");
  const [page, setPage] = useState(1);

  useEffect(() => {
    async function fetchCountries() {
      try {
        setLoading(true);
        setError(null);

        const params = new URLSearchParams({
          page: String(page),
          limit: "10",
        });

        if (search.trim()) {
          params.set("search", search.trim());
        }

        const response = await fetch(
          `http://localhost:8000/api/v1/countries/?${params.toString()}`,
        );

        if (!response.ok) {
          throw new Error("Unable to load countries.");
        }

        const result = await response.json();

        setCountries(result.data);
        setPagination(result.pagination);
      } catch {
        setError("Could not load countries. Please try again later.");
      } finally {
        setLoading(false);
      }
    }

    fetchCountries();
  }, [search, page]);

  return (
    <div className="app">
      <header className="header">
        <div className="container">
          <h1>Atlas</h1>
          <span>Country Explorer</span>
        </div>
      </header>

      <main className="container">
        <section className="hero">
          <h2>Explore the world.</h2>
          <p>
            Discover countries, geographic information and interesting facts
            from around the globe.
          </p>
        </section>

        <section className="countries">
          <h2>Countries</h2>

          <div className="search-container">
            <input
              type="text"
              placeholder="Search countries..."
              value={search}
              onChange={(event) => {
                setSearch(event.target.value);
                setPage(1);
              }}
            />
          </div>

          {loading && <p>Loading countries...</p>}

          {error && <p>{error}</p>}

          {!loading && !error && (
            <>
              <p className="results-count">
                Showing {countries.length} of {pagination?.total} countries.
              </p>

              <div className="countries-grid">
                {countries.map((country) => (
                  <CountryCard key={country.external_id} country={country} />
                ))}
              </div>

              {pagination && pagination.total_pages > 1 && (
                <div className="pagination">
                  <button
                    type="button"
                    onClick={() => setPage((current) => current - 1)}
                    disabled={page === 1}
                  >
                    Previous
                  </button>

                  <span>
                    Page {pagination.page} of {pagination.total_pages}
                  </span>

                  <button
                    type="button"
                    onClick={() => setPage((current) => current + 1)}
                    disabled={page === pagination.total_pages}
                  >
                    Next
                  </button>
                </div>
              )}
            </>
          )}
        </section>
      </main>
    </div>
  );
}

export default App;
