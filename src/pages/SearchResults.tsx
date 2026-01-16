import { useEffect, useState } from "react";
import { useSearchParams, useNavigate } from "react-router";
import ResultCard from "../components/ResultCard";
import axios from "axios";
import HeaderSearch from "../components/HeaderSearch";

function SearchResults() {
  const [results, setResults] = useState([]);
  const [isLoading, setLoading] = useState(true);

  const [searchParams] = useSearchParams();
  const query = searchParams.get("query");

  const navigate = useNavigate();

  useEffect(() => {
    const fetchResults = async () => {
      setLoading(true);

      try {
        const response = await axios.get(
          `http://localhost:8000/search?query=${query}`
        );
        setResults(response.data.results);
      } catch (error) {
        console.log("Error from Fastapi");
      }

      setLoading(false);
    };

    if (query) {
      fetchResults();
      console.log(results);
    }
  }, [query]);

  const handleSearch = (query: string) => {
    console.log(query);
    if (query.trim()) {
      navigate(`/search?query=${encodeURIComponent(query)}`);
    }
  };

  return (
    <>
      <div className="min-h-screen bg-gray-900 text-white">
        <div className="p-4 mb-4 flex flex-row items-center justify-between border-b-2 border-gray-500">
          <div className="ml-20 flex flex-row items-center" >
            <a className="text-white" href="/">KYGLE</a>
            <div className="w-xl ml-6 p-2 ">
              <HeaderSearch callback={(query: string) => handleSearch(query)} q={query!} />
            </div>
          </div>
          <a className='mr-24' href="https://kylecarey.com" target="_blank">KC</a>
        </div>
        <div className="ml-24 w-3xl">
          Search results for: {query}
          {isLoading ? (
            <p>Loading...</p>
          ) : (
            <ul>
              {results.length ? (
                results.map((result) => <ResultCard result={result} />)
              ) : (
                <p>No results found</p>
              )}
            </ul>
          )}
        </div>
      </div>
    </>
  );
}

export default SearchResults;
