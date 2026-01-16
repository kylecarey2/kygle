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
      className="flex flex-col justify-center gap-3"
    >
      <div className="flex">
        <input
          onInput={(e: React.ChangeEvent<HTMLInputElement>) =>
            setQuery(e.target.value)
          }
          type="text"
          placeholder="Search..."
          value={query}
          className="w-full h-auto px-3 border-2 border-gray-500 text-white"
        />
        <button
          type="submit"
          className=" text-white border-gray-500 w-14 border-2 border-l-0 px-2 md:px-3 py-0 md:py-1 cursor-pointer"
        >
          GO
        </button>
      </div>
    </form>
  );
}

export default HeaderSearch;
