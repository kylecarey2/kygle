function Loader() {
  return (
    <div className="">
      {/* The track (40px x 40px) */}
      <div className="relative h-10 w-10">
        {/* Square 1 */}
        <div className="absolute top-0 left-0 h-2.5 w-2.5 bg-white animate-square-path"></div>

        {/* Square 2 (Delayed by 1 second to "chase") */}
        <div className="absolute top-0 left-0 h-2.5 w-2.5 bg-white animate-square-path [animation-delay:-.75s]"></div>
      </div>
    </div>
  );
}

export default Loader;
