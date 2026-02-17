import { useNavigate } from "react-router";
import Footer from "../components/Footer";
import HeaderSearch from "../components/HeaderSearch";

function About() {
  const navigate = useNavigate();

  const handleSearch = (query: string) => {
    console.log(query);
    if (query.trim()) {
      navigate(`/search?query=${encodeURIComponent(query.trim())}`);
    }
  };

  return (
    <>
      <div className="text-white text-4xl font-extrabold text-center block sm:hidden bg-gray-900 pt-4">
        <a className="mt-4 pt-4" href="/">KYGLE</a>
      </div>
      <div className="py-2 sm:py-4 px-4 sticky top-0 bg-gray-900 flex flex-row items-center justify-center md:justify-between border-b-2 border-gray-500 text-white">
        <div className="md:ml-20 flex flex-row items-center overflow-hidden ">
          <a className="text-white hidden sm:block" href="/">
            KYGLE
          </a>
          <div className="w-sm md:w-xl sm:ml-6 p-2">
            <HeaderSearch callback={(query: string) => handleSearch(query)} />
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
      <div className="flex-1 flex sm:items-center justify-center bg-gray-900 text-white px-4 py-8 sm:py-0">
        <div className="w-full mt-4 max-w-6xl justify-center">
          <p className="text-2xl font-bold underline">About Kygle</p>
          <p>
            Kygle is a full-stack search engine built from scratch to explore
            how modern search systems work end to end. The project combines a
            Python FastAPI backend, a React frontend, and a lightweight SQLite3
            database-intentionally keeping the stack simple to highlight the
            core engineering behind crawling, indexing, and retrieval.
          </p>
          <br />
          <p>
            At the heart of Kygle is a custom-built, high-performance C++
            multithreaded web crawler. The search interface and API layer were
            designed specifically to surface and demonstrate the capabilities of
            this crawler, turning raw web data into a searchable experience.
          </p>
          <br />
          <p>
            Intermittently, between February 6-8, 2026, the crawler indexed content
            from 75+ distinct domains, collecting over one million pages and
            sustaining a speed of 8,500 pages per minute on a single machine.
            The goal was not just scale, but correctness, efficiency, and
            responsible crawling.
          </p>
          <br />
          <p>
            Kygle is a hands-on exploration of concurrent + parallel systems,
            networking, parsing, indexing, and search ranking, built as a
            learning project, but engineered and inspired by production
            principles.
          </p>
          <br />
          <p>
            You can find this project on GitHub{" "}
            <a
              className="text-gray-500 underline"
              href="https://github.com/kylecarey2/kygle"
            >
              here
            </a>
            .
          </p>
        </div>
      </div>
      <Footer />
    </>
  );
}

export default About;
