import { createRoot } from "react-dom/client";
import { BrowserRouter, Routes, Route } from "react-router";
import "./index.css";
import App from "./pages/StartPage.tsx";
import SearchResults from "./pages/SearchResults.tsx";
import NotFound from "./pages/NotFound.tsx";
import About from "./pages/About.tsx";
import WhatToSearch from "./pages/WhatToSearch.tsx";

createRoot(document.getElementById("root")!).render(
  <BrowserRouter>
    <Routes>
      <Route path="/" element={<App />} />
      <Route path="/search" element={<SearchResults />} />
      <Route path="/about" element={<About />} />
      <Route path="/what" element={<WhatToSearch />} />
      <Route path="*" element={<NotFound />} />
    </Routes>
  </BrowserRouter>,
);
