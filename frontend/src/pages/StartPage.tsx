import { useNavigate } from "react-router";
import SearchBar from "../components/SearchBar";
import Footer from "../components/Footer";

function App() {
  const navigate = useNavigate();

  // Redirect to the search route
  const handleSearch = (query: string) => {
    console.log(query);
    if (query.trim()) {
      navigate(`/search?query=${encodeURIComponent(query.trim())}`);
    }
  };

  return (
    <>
      <div className="flex-1 flex sm:items-center justify-center bg-gray-900 px-4 py-8 sm:py-0">
        <div className="w-full max-w-2xl justify-center text-center">
          <h1 className="mb-4 text-7xl sm:text-9xl overflow-hidden font-extrabold text-white">KYGLE</h1>
          <SearchBar callback={(query: string) => handleSearch(query)} />
          <a className="text-white underline" href="/what">Not sure what to search?</a>
        </div>
      </div>
      <Footer />
    </>
  );
}

export default App;
