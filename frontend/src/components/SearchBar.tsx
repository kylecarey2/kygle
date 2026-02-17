import React, { useState, useEffect } from "react";

interface SearchBarProps {
  callback: (query: string) => void;
}

function SearchBar({ callback }: SearchBarProps) {
  const [query, setQuery] = useState("");
  const [dots, setDots] = useState(".");

  // Dynamic placeholder
  useEffect(() => {
    // Performance
    if (query) {
      return;
    }

    // Interval and setting dots
    const interval = setInterval(() => {
      setDots((prev) => (prev.length === 3 ? "." : prev + "."));
    }, 600);

    return () => clearInterval(interval);
  }, [query]);

  const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    callback(query);
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="flex flex-col justify-center gap-3 mb-4"
    >
      <div className="flex h-12 sm:h-14 gap-0">
        <input
          onInput={(e: React.ChangeEvent<HTMLInputElement>) =>
            setQuery(e.target.value)
          }
          type="text"
          placeholder={`Search${dots}`}
          className="w-full h-full px-3 sm:px-4 text-sm sm:text-base border-2 border-gray-500 text-white focus:outline-none focus:border-gray-400"
        />
        <button
          type="submit"
          className="text-white border-gray-500 w-12 sm:w-14 border-2 border-l-0 px-2 py-0 cursor-pointer text-sm sm:text-base font-semibold"
        >
          GO
        </button>
      </div>
    </form>
  );
}

export default SearchBar;
