import { useState } from "react";

interface SearchBarProps {
  callback: (query: string) => void;
  q?: string;
}

function HeaderSearch({ callback, q }: SearchBarProps) {
  const [query, setQuery] = useState(q ?? '');

  const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    callback(query);
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="flex flex-col justify-center w-full"
    >
      <div className="flex w-full h-10">
        <input
          onInput={(e: React.ChangeEvent<HTMLInputElement>) =>
            setQuery(e.target.value)
          }
          type="text"
          placeholder="Search..."
          value={query}
          className="flex-1 h-auto px-3 border-2 border-gray-500 text-white focus:outline-none focus:border-gray-400"
        />
        <button
          type="submit"
          className="text-white border-gray-500 w-14 border-2 border-l-0 px-2 md:px-3 py-0 md:py-1 cursor-pointer text-sm sm:text-base font-semibold"
        >
          GO
        </button>
      </div>
    </form>
  );
}

export default HeaderSearch;
