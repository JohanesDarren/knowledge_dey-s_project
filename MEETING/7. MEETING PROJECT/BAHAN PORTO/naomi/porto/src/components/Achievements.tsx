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

export default function Achievements() {
  return (
    <section className="w-full bg-inverse-surface pt-32 pb-section-gap relative">
      {/* Top transition from white (Pillars) */}
      <div className="absolute top-0 left-0 w-full h-32 bg-gradient-to-b from-white to-transparent z-10 pointer-events-none"></div>
      
      <motion.div 
        className="max-w-container-max mx-auto px-gutter relative z-10"
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true, margin: "-100px" }}
        variants={staggerContainer}
      >
        <motion.div variants={fadeInUp} className="flex flex-col md:flex-row justify-between items-end mb-16">
          <div>
            <h2 className="script-font text-5xl md:text-6xl text-primary-fixed mb-2">Accolades</h2>
            <h3 className="font-headline-lg font-semibold text-2xl md:text-headline-lg text-surface uppercase tracking-widest">Achievements</h3>
          </div>
          <p className="text-surface-variant max-w-sm text-left md:text-right mt-4 md:mt-0 font-body-md text-body-md">
              Recognized for excellence in communication, broadcasting, and leadership on national platforms.
          </p>
        </motion.div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {/* Achievement 1 */}
          <motion.div variants={fadeInUp} className="dark-glass p-8 rounded-2xl relative overflow-hidden group">
            <span className="material-symbols-outlined text-primary-fixed-dim text-4xl mb-6 block">mic_external_on</span>
            <div className="text-4xl md:text-5xl font-bold text-surface/20 absolute bottom-4 right-4 z-0">01</div>
            <h4 className="font-headline-md font-semibold text-headline-md text-surface mb-2 relative z-10">1st Runner Up</h4>
            <p className="font-body-lg text-body-lg text-primary-fixed-dim mb-4 relative z-10">International News Casting</p>
            <div className="w-12 h-1 bg-secondary rounded-full mt-8"></div>
          </motion.div>
          {/* Achievement 2 */}
          <motion.div variants={fadeInUp} className="dark-glass p-8 rounded-2xl relative overflow-hidden group lg:mt-8">
            <span className="material-symbols-outlined text-secondary-fixed text-4xl mb-6 block">podcasts</span>
            <div className="text-4xl md:text-5xl font-bold text-surface/20 absolute bottom-4 right-4 z-0">02</div>
            <h4 className="font-headline-md font-semibold text-headline-md text-surface mb-2 relative z-10">Juara 2</h4>
            <p className="font-body-lg text-body-lg text-secondary-fixed mb-4 relative z-10">National Podcast Competition</p>
            <div className="w-12 h-1 bg-primary rounded-full mt-8"></div>
          </motion.div>
          {/* Achievement 3 */}
          <motion.div variants={fadeInUp} className="dark-glass p-8 rounded-2xl relative overflow-hidden group md:col-span-2 lg:col-span-1 lg:mt-16">
            <span className="material-symbols-outlined text-tertiary-fixed-dim text-4xl mb-6 block">military_tech</span>
            <div className="text-4xl md:text-5xl font-bold text-surface/20 absolute bottom-4 right-4 z-0">03</div>
            <h4 className="font-headline-md font-semibold text-headline-md text-surface mb-2 relative z-10">Paskibra</h4>
            <p className="font-body-lg text-body-lg text-tertiary-fixed-dim mb-4 relative z-10">Leadership &amp; Discipline Awards</p>
            <div className="w-12 h-1 bg-tertiary-container rounded-full mt-8"></div>
          </motion.div>
        </div>
      </motion.div>
      {/* Decorative background dots for dark section */}
      <div 
        className="absolute inset-0 opacity-10 pointer-events-none" 
        style={{ backgroundImage: "radial-gradient(circle, #ffffff 1px, transparent 1px)", backgroundSize: "32px 32px" }}
      ></div>
    </section>
  );
}
