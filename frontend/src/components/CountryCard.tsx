import type { Country } from "../types/country";

interface CountryCardProps {
  country: Country;
}

function CountryCard({ country }: CountryCardProps) {
  const population = new Intl.NumberFormat("en-US").format(country.population);

  const area =
    country.area !== null
      ? `${new Intl.NumberFormat("en-US").format(country.area)} km²`
      : "Not available";

  return (
    <article className="country-card">
      <div className="country-card-header">
        <span className="country-flag">{country.flag || "🌍"}</span>

        {country.code && <span className="country-code">{country.code}</span>}
      </div>

      <h3>{country.name}</h3>

      <p className="official-name">{country.official_name}</p>

      <div className="country-details">
        <div>
          <span>Capital</span>
          <strong>{country.capital.join(", ") || "Not available"}</strong>
        </div>

        <div>
          <span>Region</span>
          <strong>{country.region}</strong>
        </div>

        <div>
          <span>Population</span>
          <strong>{population}</strong>
        </div>

        <div>
          <span>Area</span>
          <strong>{area}</strong>
        </div>
      </div>
    </article>
  );
}

export default CountryCard;
