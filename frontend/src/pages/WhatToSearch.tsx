import { useNavigate } from "react-router";
import Footer from "../components/Footer";
import HeaderSearch from "../components/HeaderSearch";

function WhatToSearch() {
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
        <a className="mt-4 pt-4" href="/">
          KYGLE
        </a>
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
          <p className="text-2xl font-bold underline">What to Search?</p>
          <p>
            Given that there are ~1 million pages indexed on Kygle (Google has{" "}
            <a
              className="underline text-gray-500"
              href="https://thecapitolforum.com/google_antitrust_trial_2023/"
            >
              ~400 billion
            </a>
            ), searching for seemingly trivial things on Kygle will not give
            results.
          </p>
          <br />
          <p className="font-bold">Some example domains Kygle has indexed:</p>
          <ul className="list-disc ml-5">
            <li>
              <a className="underline text-gray-500" href="https://ohio.edu">
                ohio.edu
              </a>{" "}
              (Ohio University's website)
            </li>
            <li>
              <a className="underline text-gray-500" href="https://foxnews.com">
                foxnews.com
              </a>{" "}
              (Fox News)
            </li>
            <li>
              <a className="underline text-gray-500" href="https://cnn.com">
                cnn.com
              </a>{" "}
              (CNN News)
            </li>
            <li>
              <a className="underline text-gray-500" href="https://espn.com">
                espn.com
              </a>{" "}
              (ESPN - sports)
            </li>
            <li>
              <a className="underline text-gray-500" href="https://arxiv.org">
                arxiv.org
              </a>{" "}
              (Academic papers)
            </li>
            <li>
              <a className="underline text-gray-500" href="https://hudl.com">
                hudl.com
              </a>{" "}
              (Hudl - sports technology company)
            </li>
            <li>
              Many other news sites, sports sites, universities, and data based
              websites...
            </li>
          </ul>
          <br />
          <p className="font-bold">Some example searches:</p>
          <ul className="list-disc ml-5">
            <li>"ohio university undergraduate admissions"</li>
            <li>"the masters"</li>
            <li>"giraffe fun facts"</li>
            <li>"scottie scheffler career stats"</li>
            <li>"nba 2026 all star"</li>
            <li>"history of the united states"</li>
          </ul>
        </div>
      </div>
      <Footer />
    </>
  );
}

export default WhatToSearch;
