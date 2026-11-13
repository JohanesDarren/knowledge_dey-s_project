import React from 'react';
import { motion } from 'motion/react';

const fadeInUp = {
  hidden: { opacity: 0, y: 30 },
  visible: { opacity: 1, y: 0, transition: { duration: 0.8, ease: "easeOut" } }
};

const staggerContainer = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: {
      staggerChildren: 0.2
    }
  }
};

export default function Gallery() {
  return (
    <section className="w-full bg-[#18181b] pt-24 pb-40 relative overflow-hidden" id="gallery">
      {/* Top transition */}
      <div className="absolute top-0 left-0 w-full h-32 bg-gradient-to-b from-inverse-surface to-transparent z-10 pointer-events-none"></div>

      {/* Dark dotted background */}
      <div className="absolute inset-0 z-0 opacity-20" style={{ backgroundImage: 'radial-gradient(circle, #ffffff 1px, transparent 1px)', backgroundSize: '16px 16px' }}></div>
      
      <div className="max-w-7xl mx-auto px-4 sm:px-8 relative z-10">
        <motion.div 
          className="grid grid-cols-1 lg:grid-cols-12 gap-12 items-center"
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-100px" }}
          variants={staggerContainer}
        >
          {/* Left Side: Mockup */}
          <motion.div 
            className="lg:col-span-5 relative w-full h-[420px] sm:h-[550px] flex items-center justify-center lg:justify-start"
            variants={fadeInUp}
          >
            {/* Notebook Container - scaled on mobile to fit perfectly, preserving complex absolute positionings */}
            <div className="relative w-[360px] h-[480px] bg-[#F9F9F9] rounded-r-3xl rounded-l-md shadow-2xl ml-4 sm:ml-12 rotate-[-2deg] flex-shrink-0 scale-[0.8] sm:scale-100 transform transform-gpu origin-center lg:origin-left">
              
              {/* Spiral binding */}
              <div className="absolute top-0 -left-8 h-full w-12 flex flex-col justify-evenly py-8 z-20">
                  {[...Array(12)].map((_, i) => (
                    <div key={i} className="relative w-full h-4">
                        {/* Hole */}
                        <div className="absolute right-3 top-1/2 -translate-y-1/2 w-4 h-4 bg-[#18181b] rounded-full shadow-inner"></div>
                        {/* Ring */}
                        <div className="absolute left-0 top-1/2 -translate-y-1/2 w-10 h-2 bg-gradient-to-b from-gray-300 via-gray-100 to-gray-400 rounded-full shadow-md z-10 border border-gray-400/50"></div>
                    </div>
                  ))}
              </div>

              {/* Tabs */}
              <div className="absolute top-12 -right-9 h-[80%] w-9 flex flex-col z-0">
                  {['Branding', 'Media', 'Logofolio', 'Visual Identity', 'Posters'].map((tab, i) => (
                    <div key={i} className="bg-[#F9F9F9] text-[10px] font-bold text-gray-400 py-4 px-1 rounded-r-md shadow-sm border-b border-t border-r border-[#e5e5e5] flex items-center justify-center flex-1" style={{ writingMode: 'vertical-rl', transform: 'rotate(180deg)' }}>
                      {tab}
                    </div>
                  ))}
              </div>

              {/* Page Content */}
              <div className="relative z-10 w-full h-full p-8 overflow-hidden rounded-r-3xl border border-white">
                <h2 className="script-font text-6xl text-[#6e0f12] -rotate-6 transform origin-left leading-tight mt-8 tracking-tight">
                  Visual<br/>Identity
                </h2>

                {/* Sticky Notes */}
                <div className="absolute bottom-20 right-6 w-40 bg-[#fef08a] p-4 rotate-3 shadow-sm shadow-gray-400/30">
                    <div className="absolute -top-2 left-1/2 -translate-x-1/2">
                         <div className="w-3 h-3 bg-red-400 rounded-full shadow-md"></div>
                    </div>
                    <p className="font-serif text-xs text-gray-800 italic mt-2 text-center">"Bringing concepts to life."</p>
                </div>
              </div>

              {/* ID Card */}
              <div className="absolute -bottom-12 -left-16 w-52 bg-[#d96677] p-2 pb-10 rounded-2xl shadow-2xl transform rotate-[-8deg] z-40 transition-transform hover:rotate-[-5deg]">
                  <div className="w-full bg-white rounded-xl overflow-hidden border-2 border-[#b84e5e] shadow-inner relative">
                       <div className="h-52 w-full">
                          <img alt="Naomi Putri" src="https://lh3.googleusercontent.com/aida-public/AB6AXuASg8hosrRO1qRSO7J_AdiP2gv3Wo5smOAIC-260LWaD9V3dsb0LxeQciEe7b-wuTbwEEXqw_tL-Jo2rfUHxaH7DD6Zv5CYsgO8WFnCUb4kvCznwgJMhyQG3mkQrKDIAZKNvCm36fN_d-cfyCGPa_I4AOjM2w3TaqTLEMUxtcMugcXmJ45SLCdf3vr74WugvnNJ1CVOHBdDRdf27dDRtzwuWnK7AuuYYYd08IRFub0KZ9WB6381lnmxDdv7vJ0_swpd7tVYhpO43qw" className="w-full h-full object-cover" />
                       </div>
                  </div>
                  <div className="absolute bottom-4 left-6 right-6 bg-white py-2 px-2 rounded-lg shadow-md transform rotate-2">
                       <h3 className="font-bold text-gray-900 leading-tight text-xs text-center">Naomi<br/>Putri</h3>
                  </div>
                  {/* Clip at top */}
                  <div className="absolute -top-6 left-12 w-10 h-10 bg-[#d96677] rounded-full shadow-lg border-2 border-[#b84e5e] flex items-center justify-center z-10">
                       <div className="w-2 h-4 border-2 border-gray-300 rounded-md -mt-8"></div>
                  </div>
              </div>

            </div>
          </motion.div>

          {/* Right Side: Text & Skills */}
          <motion.div 
            className="lg:col-span-7 flex flex-col justify-center text-[#e4e4e7] pt-0 lg:pt-0 pl-0 lg:pl-12"
            variants={fadeInUp}
          >
             <div className="grid grid-cols-1 md:grid-cols-2 gap-6 sm:gap-8 text-sm sm:text-base text-zinc-400 mb-8 sm:mb-10">
                <p>
                   I am a <strong className="text-zinc-200">Public Relations</strong> professional and my passion is creating visual and narrative stories that resonate and leave a lasting impression.
                </p>
                <div>
                   <p className="font-bold text-zinc-200 mb-2">My strong point — flexibility.</p>
                   <p>I don't limit myself to one approach, but constantly explore new horizons in media relations, event management, and corporate identity.</p>
                </div>
             </div>

             <div className="mb-10 sm:mb-12">
                 <p className="font-bold text-[#e4e4e7] text-xs sm:text-sm uppercase tracking-[0.15em] border-b border-zinc-700 pb-4 max-w-xl">
                    Communication does not tolerate boundaries, so I am always ready to offer a fresh perspective on your project.
                 </p>
             </div>

             <div className="grid grid-cols-1 sm:grid-cols-2 gap-8 sm:gap-14">
                <div>
                   <h4 className="text-[#f472b6] font-bold text-xl sm:text-2xl mb-4 sm:mb-6 uppercase tracking-widest font-headline-md">Soft Skills</h4>
                   <ul className="space-y-2 text-sm sm:text-base text-zinc-300 font-medium tracking-wide grid grid-cols-2 sm:grid-cols-1 gap-x-4">
                      <li>Adaptability</li>
                      <li>Communication</li>
                      <li>Responsibility</li>
                      <li>Meeting Deadlines</li>
                      <li>Structured Thinking</li>
                      <li>Attention to Detail</li>
                   </ul>
                </div>
                <div>
                   <h4 className="text-[#f472b6] font-bold text-xl sm:text-2xl mb-4 sm:mb-6 uppercase tracking-widest font-headline-md">Hard Skills</h4>
                   <div className="flex flex-wrap gap-2 sm:gap-3">
                      {['PR', 'Events', 'Media', 'Branding', 'Strategy', 'Writing'].map(skill => (
                         <div key={skill} className="bg-white text-black font-bold py-2 px-3 sm:px-4 rounded-md text-xs sm:text-sm flex items-center justify-center">
                            {skill}
                         </div>
                      ))}
                   </div>
                </div>
             </div>
             
             <div className="mt-12 border border-zinc-700 rounded-xl p-6 grid grid-cols-1 sm:grid-cols-3 gap-6 sm:gap-4 text-xs uppercase tracking-wider font-semibold text-zinc-300">
                 <div className="space-y-4 sm:space-y-6 flex flex-col justify-center">
                    <p className="text-zinc-200">Media Planning</p>
                    <p className="text-zinc-200 border-t sm:border-t-0 border-zinc-700 pt-4 sm:pt-0">Branding</p>
                 </div>
                 <div className="space-y-4 sm:space-y-6 sm:border-l border-zinc-700 sm:pl-6 flex flex-col justify-center">
                    <p className="text-zinc-200 border-t sm:border-t-0 border-zinc-700 pt-4 sm:pt-0">Event Organizing</p>
                    <p className="text-zinc-200 border-t sm:border-t-0 border-zinc-700 pt-4 sm:pt-0">Public Speaking</p>
                 </div>
                 <div className="space-y-4 sm:space-y-6 sm:border-l border-zinc-700 sm:pl-6 flex flex-col justify-center">
                    <p className="text-zinc-200 border-t sm:border-t-0 border-zinc-700 pt-4 sm:pt-0">Corporate Identity</p>
                    <p className="text-zinc-200 border-t sm:border-t-0 border-zinc-700 pt-4 sm:pt-0">Social Media</p>
                 </div>
             </div>
          </motion.div>
        </motion.div>
      </div>
    </section>
  );
}
