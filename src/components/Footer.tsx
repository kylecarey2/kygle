function Footer() {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="flex w-full flex-row flex-wrap bg-gray-900 text-white items-center gap-y-6 gap-x-12 px-6 border-t-2 border-gray-500 py-6 text-center justify-center sm:justify-between">
      <h1>&copy; Kyle Carey {currentYear}</h1>
      <div className="flex flex-row gap-6">
        <a
          className="underline"
          href="https://kylecarey.com/blog"
          target="_blank"
        >
          About
        </a>
        <a
          className="underline"
          href="mailto:kyle@kylecarey.com?subject=Kygle Inquiry"
        >
          Contact
        </a>
        {/* <p>Placeholder</p> */}
      </div>
    </footer>
  );
}

export default Footer;
