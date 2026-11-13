import React from 'react';
import Hero from './components/Hero';
import About from './components/About';
import Achievements from './components/Achievements';
import Pillars from './components/Pillars';
import Gallery from './components/Gallery';
import Footer from './components/Footer';

export default function App() {
  return (
    <div className="text-on-surface font-body-md selection:bg-secondary-fixed selection:text-on-secondary-fixed">
      <main className="relative block">
        <div className="blob-1"></div>
        <div className="blob-2"></div>
        
        <Hero />
        <About />
        <Achievements />
        <Pillars />
        <Gallery />
      </main>
      <Footer />
    </div>
  );
}
