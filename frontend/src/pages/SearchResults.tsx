import { useEffect, useState } from "react";
import { useSearchParams, useNavigate } from "react-router";
import ResultCard from "../components/ResultCard";
import axios from "axios";
import HeaderSearch from "../components/HeaderSearch";
import Footer from "../components/Footer";
import Loader from "../components/Loader";
import Pagination from "../components/Pagination";

const RESULTS_PER_PAGE = 20;

function SearchResults() {
  const [results, setResults] = useState([]);
  const [isLoading, setLoading] = useState(true);
  const [queryTime, setQueryTime] = useState(0);
  const [fetchTime, setFetchTime] = useState(0);
  const [totalDocs, setTotalDocs] = useState(0);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  const [searchParams] = useSearchParams();
  const query = searchParams.get("query") ?? "";

  // Pagination stuff
  const [showResults, setShowResults] = useState([]);
  let page = 1;
  const [totalPages, setTotalPages] = useState(0);

  const navigate = useNavigate();

  useEffect(() => {
    const fetchResults = async () => {
      const startTime = performance.now();
      setLoading(true);

      try {
        const response = await axios.get(
          `http://localhost:8000/search?query=${query}`,
        );
        setResults(response.data.results);
        setQueryTime(response.data.elapsed_time);
        setTotalDocs(response.data.total_docs);
        setShowResults(response.data.results.slice(0, RESULTS_PER_PAGE));
        setTotalPages(
          Math.ceil(response.data.results.length / RESULTS_PER_PAGE),
        );

        if (errorMessage) {
          setErrorMessage(null);
        }
      } catch (error) {
        console.log("Error from Fastapi");
        setErrorMessage("Error loading your request");
      } finally {
        setLoading(false);
        const endTime = performance.now();
        const duration = (endTime - startTime) / 1000;
        setFetchTime(Math.max(duration - queryTime, 0));
      }
    };

    if (query) {
      fetchResults();
      console.log(results);
    } else {
      navigate("/");
    }
  }, [query]);

  const handleSearch = (query: string) => {
    console.log(query);
    if (query.trim()) {
      navigate(`/search?query=${encodeURIComponent(query.trim())}`);
    }
  };

  const updateShownResults = (newPage: number) => {
    page = newPage;
    setShowResults(
      results.slice((page - 1) * RESULTS_PER_PAGE, page * RESULTS_PER_PAGE),
    );
  };

  return (
    <>
      <div className="flex-1 flex flex-col bg-gray-900 text-white">
        <h1 className="text-white text-4xl font-extrabold text-center mt-4 block sm:hidden">
          <a href="/">KYGLE</a>
        </h1>
        <div className="py-2 sm:py-4 px-4 mb-4 sticky top-0 bg-gray-900 flex flex-row items-center justify-center md:justify-between border-b-2 border-gray-500">
          <div className="md:ml-20 flex flex-row items-center overflow-hidden">
            <a className="text-white hidden sm:block" href="/">
              KYGLE
            </a>
            <div className="w-sm md:w-xl sm:ml-6 p-2">
              <HeaderSearch
                callback={(query: string) => handleSearch(query)}
                q={query}
              />
            </div>
          </div>
          <a
            className="mr-24 hidden lg:block"
            href="https://kylecarey.com"
            target="_blank"
          >
            KC
          </a>
        </div>
        {isLoading ? (
          <div className="flex-1 flex items-center justify-center ">
            <Loader />
          </div>
        ) : (
          <div className="flex flex-row pt-1 px-4 sm:px-12 md:px-24 gap-4 overflow-hidden">
            <div className="flex-1 min-w-0">
              {results.length ? (
                <>
                  <p className="mb-1 text-center sm:text-left">
                    {results.length} total results
                  </p>
                  {showResults.map((result, index) => (
                    <ResultCard key={index} result={result} />
                  ))}
                  <div className="block xl:hidden">
                    <Pagination
                      totalPages={totalPages}
                      updatePage={(page: number) => updateShownResults(page)}
                    />
                  </div>
                </>
              ) : (
                <p className="text-center xl:text-left">No results found</p>
              )}
              {errorMessage && (
                <p className="text-center xl:text-left">{errorMessage}</p>
              )}
            </div>
            <div className="w-80 h-auto hidden xl:block shrink-0">
              <div className="p-6 border-2 border-gray-500">
                <h1 className="text-xl font-extrabold text-center mb-2">
                  Stats for Nerds
                </h1>
                <p>Query time: {queryTime.toFixed(5)}s</p>
                <p>Fetch time: {fetchTime.toFixed(5)}s</p>
                <p>Total Documents: {totalDocs}</p>
                <Pagination
                  totalPages={totalPages}
                  updatePage={(page: number) => updateShownResults(page)}
                />
              </div>
            </div>
          </div>
        )}
      </div>
      <Footer />

      {/* <div className="sticky bottom-0 flex justify-end">
        <Pagination
          totalPages={totalPages}
          updatePage={(page: number) => updateShownResults(page)}
        />
      </div> */}
    </>
  );
}

export default SearchResults;
