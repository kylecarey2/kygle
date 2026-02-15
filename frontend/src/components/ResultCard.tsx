interface ResultCardProps {
  result: {
    ranking: number;
    url: string;
    title: string;
    score: number;
  };
}

function ResultCard({ result }: ResultCardProps) {
  // Format data
  let formattedResult = result.ranking < 10 ? "0" + result.ranking.toString() : result.ranking;

  let queryIdx = result.url.indexOf("?");
  let formattedUrl = result.url.substring(
    result.url.indexOf("https://") + 8,
    queryIdx == -1 ? undefined : queryIdx
  );
  if (queryIdx != -1) {
    formattedUrl += "?...";
  }

  return (
    <a className="block rounded" href={result.url} target="_blank" rel="noopener noreferrer">
      <div className="flex mb-4 flex-row hover:bg-black/15 min-w-0 min-h-18 p-4">
        <h1 className="text-2xl">{formattedResult}.</h1>
        <div className="ml-4 min-w-0">
          <p className="text-wrap hover:decoration-solid">{result.title}</p>
          <p className="text-gray-600 truncate">{formattedUrl}</p>
        </div>
      </div>
    </a>
  );
}

export default ResultCard;
