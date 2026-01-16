import { useNavigate } from "react-router";
import SearchBar from "../components/SearchBar";

function App() {
  const navigate = useNavigate();

  // Redirect to the search route
  const handleSearch = (query: string) => {
    console.log(query);
    if (query.trim()) {
      navigate(`/search?query=${encodeURIComponent(query)}`);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-900">
      <div className="w-2xl flex-col justify-center text-center p-6 mb-10">
        <h1 className="mb-4 text-9xl font-extrabold text-white ">KYGLE</h1>
        <SearchBar callback={(query: string) => handleSearch(query)} />
      </div>
    </div>
  );
}

export default App;
