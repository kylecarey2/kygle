import Footer from "../components/Footer";

function NotFound() {
  return (
    <>
      <div className="flex-1 flex items-center justify-center bg-gray-900 text-white">
        <div className="p-6 border-2 border-gray-500 text-center">
          <h1 className="font-extrabold text-3xl mb-2">404 Not Found</h1>
          <p>
            Return{" "}
            <a className="text-gray-500 underline" href="/">
              Home
            </a>
          </p>
        </div>
      </div>
      <Footer />
    </>
  );
}

export default NotFound;
