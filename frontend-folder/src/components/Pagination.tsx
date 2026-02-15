import { useState } from "react";

interface PaginationProps {
  totalPages: number;
  updatePage: (newPage: number) => void;
}

function Pagination({ totalPages, updatePage }: PaginationProps) {
  const [currentPage, setCurrentPage] = useState(totalPages == 0 ? 0 : 1);
  const [leftAllowed, setLeftAllowed] = useState(currentPage - 1 > 0);
  const [rightAllowed, setRightAllowed] = useState(
    currentPage + 1 < totalPages,
  );

  const changePage = (newPage: number) => {
    setCurrentPage(newPage);
    setLeftAllowed(newPage - 1 > 0);
    setRightAllowed(newPage < totalPages);
    window.scrollTo(0, 0);
    updatePage(newPage);
  };

  return (
    <div className="flex flex-row items-center justify-center text-white p-4 ">
      {leftAllowed ? (
        <button
          onClick={() => changePage(currentPage - 1)}
          className="text-2xl mr-4 cursor-pointer"
        >
          &lt;
        </button>
      ) : (
        <button className="text-2xl mr-4 text-gray-500 cursor-not-allowed">
          &lt;
        </button>
      )}

      <p>
        {currentPage}/{totalPages}
      </p>

      {rightAllowed ? (
        <button
          onClick={() => changePage(currentPage + 1)}
          className="text-2xl ml-4 cursor-pointer"
        >
          &gt;
        </button>
      ) : (
        <button className="text-2xl ml-4 text-gray-500 cursor-not-allowed">
          &gt;
        </button>
      )}
    </div>
  );
}

export default Pagination;
