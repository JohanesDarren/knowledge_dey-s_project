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

export default function Pillars() {
  return (
    <section className="max-w-container-max mx-auto px-gutter mb-section-gap" id="experience">
      <motion.div 
        className="text-center mb-16"
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true, margin: "-100px" }}
        variants={fadeInUp}
      >
        <h2 className="font-headline-lg text-headline-lg font-semibold text-on-surface mb-4">Professional Pillars</h2>
        <div className="w-24 h-1 bg-primary mx-auto"></div>
      </motion.div>
      <motion.div 
        className="grid grid-cols-1 lg:grid-cols-3 gap-0 border-y border-outline-variant/50"
        initial="hidden"
        whileInView="visible"
        viewport={{ once: true, margin: "-100px" }}
        variants={staggerContainer}
      >
        {/* PR Pillar */}
        <motion.div variants={fadeInUp} className="p-6 md:p-8 lg:border-r border-b lg:border-b-0 border-outline-variant/50 hover:bg-surface-container-low transition-colors duration-300 relative group">
          <div className="absolute top-4 left-4 text-outline/20 font-serif text-6xl md:text-8xl font-bold group-hover:text-primary/10 transition-colors">I</div>
          <div className="relative z-10 mt-12">
            <h3 className="font-headline-md font-semibold text-xl md:text-headline-md text-primary mb-6 flex items-center gap-2">
              <span className="material-symbols-outlined">campaign</span> Public Relations
            </h3>
            <ul className="space-y-4">
              <li className="flex items-start gap-3">
                <span className="material-symbols-outlined text-secondary text-sm mt-1">arrow_forward_ios</span>
                <div>
                  <strong className="text-on-surface block font-label-md font-semibold">Koor Humas LDKM</strong>
                  <span className="text-on-surface-variant text-sm text-body-md">Strategic internal &amp; external communication.</span>
                </div>
              </li>
              <li className="flex items-start gap-3">
                <span className="material-symbols-outlined text-secondary text-sm mt-1">arrow_forward_ios</span>
                <div>
                  <strong className="text-on-surface block font-label-md font-semibold">Study Banding</strong>
                  <span className="text-on-surface-variant text-sm text-body-md">Cross-institutional relationship building.</span>
                </div>
              </li>
            </ul>
          </div>
        </motion.div>

        {/* Sponsorship Pillar */}
        <motion.div variants={fadeInUp} className="p-6 md:p-8 lg:border-r border-b lg:border-b-0 border-outline-variant/50 hover:bg-surface-container-low transition-colors duration-300 relative group">
          <div className="absolute top-4 left-4 text-outline/20 font-serif text-6xl md:text-8xl font-bold group-hover:text-primary/10 transition-colors">II</div>
          <div className="relative z-10 mt-12">
            <h3 className="font-headline-md font-semibold text-xl md:text-headline-md text-primary mb-6 flex items-center gap-2">
              <span className="material-symbols-outlined">handshake</span> Sponsorship
            </h3>
            <ul className="space-y-4">
              <li className="flex items-start gap-3">
                <span className="material-symbols-outlined text-secondary text-sm mt-1">arrow_forward_ios</span>
                <div>
                  <strong className="text-on-surface block font-label-md font-semibold">Koor Sponsor PKKMBJ</strong>
                  <span className="text-on-surface-variant text-sm text-body-md">Secured funding and corporate partnerships.</span>
                </div>
              </li>
              <li className="flex items-start gap-3">
                <span className="material-symbols-outlined text-secondary text-sm mt-1">arrow_forward_ios</span>
                <div>
                  <strong className="text-on-surface block font-label-md font-semibold">Inaugurasi</strong>
                  <span className="text-on-surface-variant text-sm text-body-md">Financial resource management for major events.</span>
                </div>
              </li>
            </ul>
          </div>
        </motion.div>

        {/* Events Pillar */}
        <motion.div variants={fadeInUp} className="p-6 md:p-8 hover:bg-surface-container-low transition-colors duration-300 relative group">
          <div className="absolute top-4 left-4 text-outline/20 font-serif text-6xl md:text-8xl font-bold group-hover:text-primary/10 transition-colors">III</div>
          <div className="relative z-10 mt-12">
            <h3 className="font-headline-md font-semibold text-xl md:text-headline-md text-primary mb-6 flex items-center gap-2">
              <span className="material-symbols-outlined">star</span> Event Management
            </h3>
            <ul className="space-y-4">
              <li className="flex items-start gap-3">
                <span className="material-symbols-outlined text-secondary text-sm mt-1">arrow_forward_ios</span>
                <div>
                  <strong className="text-on-surface block font-label-md font-semibold">PJ Lomba &amp; Bina Desa</strong>
                  <span className="text-on-surface-variant text-sm text-body-md">Project lead for community and competitive events.</span>
                </div>
              </li>
              <li className="flex items-start gap-3">
                <span className="material-symbols-outlined text-secondary text-sm mt-1">arrow_forward_ios</span>
                <div>
                  <strong className="text-on-surface block font-label-md font-semibold">UKM Steril</strong>
                  <span className="text-on-surface-variant text-sm text-body-md">Logistical planning and execution.</span>
                </div>
              </li>
            </ul>
          </div>
        </motion.div>
      </motion.div>
    </section>
  );
}
