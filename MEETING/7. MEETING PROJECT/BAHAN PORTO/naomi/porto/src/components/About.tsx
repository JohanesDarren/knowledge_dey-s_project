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

export default function About() {
  return (
    <section className="w-full bg-[#E0F2FE] py-24 relative" id="about">
      {/* Top transition from white (Hero) */}
      <div className="absolute top-0 left-0 w-full h-32 bg-gradient-to-b from-white to-transparent z-0 pointer-events-none"></div>
      
      {/* Bottom transition to white (Pillars) */}
      <div className="absolute bottom-0 left-0 w-full h-32 bg-gradient-to-t from-white to-transparent z-0 pointer-events-none"></div>

      <div className="max-w-container-max mx-auto px-gutter relative z-10">
      <motion.div 
        className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-12 gap-6 md:gap-8 relative"
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true, margin: "-100px" }}
        variants={staggerContainer}
      >
        {/* Large Image Card */}
        <motion.div variants={fadeInUp} className="sm:col-span-2 lg:col-span-5 lg:row-span-2 glass-panel p-4 rounded-xl relative z-10 rotated-card-1">
          <div className="absolute -top-4 -left-4 w-12 h-12 bg-secondary rounded-full shadow-lg z-20 flex items-center justify-center">
            <span className="material-symbols-outlined text-white text-xl">push_pin</span>
          </div>
          <img 
            alt="Naomi in professional attire holding a book" 
            className="w-full h-auto max-h-[400px] lg:max-h-none lg:h-full object-cover object-top rounded-lg sepia-[0.2]" 
            src="https://lh3.googleusercontent.com/aida-public/AB6AXuAxF5I9ZIZuyJqcFMHWdnuUvu4UnZPgIGlBCNA5smfdXn9z87VYRUPDEBMEbplf3rZvNCGEKcyF7coPssSvPaGdeFQ25S81Q4FCuXTM4jC7tCA-A8-6lLovaw8tzr1TdDelD5yAHXJ6aRjQc81T7HLTOhDCyyC8SuWi971MzhvKKU3b19X4_GGYjYKzhExwzoVgLOUA12s6URed4DCEomp1OJOZEv_gho7G2ibkGckjd3Zs2TTmEvKBviSvH6VjW-_4Hz_DO-SMz84" 
          />
          <div className="absolute bottom-8 left-8 right-8 glass-panel p-4 rounded-lg">
            <h2 className="font-headline-lg font-semibold text-headline-lg text-primary mb-1">About Me</h2>
            <p className="font-label-md font-semibold text-label-md text-on-surface-variant uppercase tracking-widest">The Strategist</p>
          </div>
        </motion.div>

        {/* Text Content Card */}
        <motion.div variants={fadeInUp} className="sm:col-span-2 lg:col-span-7 glass-panel p-6 md:p-10 rounded-xl flex flex-col justify-center">
          <div className="flex items-start gap-4 mb-6">
            <span className="material-symbols-outlined text-secondary text-2xl md:text-3xl">psychology</span>
            <div>
              <h3 className="font-headline-md font-semibold text-xl md:text-headline-md text-on-surface mb-2">High Adaptability &amp; Strategic Approach</h3>
              <p className="font-body-md text-body-md text-on-surface-variant">
                  I thrive in dynamic environments where strategic thinking is paramount. My approach is rooted in careful observation and proactive problem-solving, ensuring every communication effort hits its mark.
              </p>
            </div>
          </div>
          <div className="border-t border-outline-variant/30 my-6"></div>
          <div className="flex items-start gap-4">
            <span className="material-symbols-outlined text-secondary text-2xl md:text-3xl">record_voice_over</span>
            <div>
              <h3 className="font-headline-md font-semibold text-xl md:text-headline-md text-on-surface mb-2">Observant &amp; Communicative</h3>
              <p className="font-body-md text-body-md text-on-surface-variant">
                  Beyond just speaking, I listen. Understanding the nuances of an audience or a situation allows me to tailor messages that resonate deeply and drive engagement.
              </p>
            </div>
          </div>
        </motion.div>

        {/* Education Mini Cards */}
        <motion.div variants={fadeInUp} className="sm:col-span-1 lg:col-span-3 glass-panel p-6 rounded-xl bg-primary-fixed/30 border-primary-fixed-dim">
          <span className="material-symbols-outlined text-primary mb-2">school</span>
          <h4 className="font-label-md font-semibold text-label-md text-primary uppercase tracking-wider mb-1">Current</h4>
          <p className="font-headline-md font-semibold text-lg md:text-[20px] text-on-surface leading-tight">Poltekkes Kemenkes Bandung</p>
          <p className="font-body-md text-xs text-on-surface-variant mt-2">2024 - Present</p>
        </motion.div>
        <motion.div variants={fadeInUp} className="sm:col-span-1 lg:col-span-4 paper-edge p-6 rounded-xl flex flex-col justify-center rotated-card-3">
          <span className="material-symbols-outlined text-outline mb-2">history_edu</span>
          <h4 className="font-label-md font-semibold text-label-md text-outline uppercase tracking-wider mb-1">Previous</h4>
          <p className="font-headline-md font-semibold text-lg md:text-[20px] text-on-surface leading-tight">SMAN 1 Soreang</p>
          <p className="font-body-md text-xs text-on-surface-variant mt-2">2021 - 2024</p>
        </motion.div>
      </motion.div>
      </div>
    </section>
  );
}
