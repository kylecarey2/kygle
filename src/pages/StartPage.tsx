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
      <div className="flex-1 flex items-center justify-center bg-gray-900">
        <div className="w-2xl flex-col justify-center text-center p-6 mb-10">
          <h1 className="mb-4 text-9xl font-extrabold text-white">KYGLE</h1>
          <SearchBar callback={(query: string) => handleSearch(query)} />
        </div>
      </div>
      <Footer />
    </>
  );
}

export default App;
