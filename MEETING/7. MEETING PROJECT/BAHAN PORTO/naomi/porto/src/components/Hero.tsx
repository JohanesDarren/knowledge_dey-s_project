import React from 'react';
import { motion } from 'motion/react';

const fadeInUp = {
  hidden: { opacity: 0, y: 30 },
  visible: { opacity: 1, y: 0, transition: { duration: 0.8, ease: "easeOut" } }
};

const slideInLeft = {
  hidden: { opacity: 0, x: -50 },
  visible: { opacity: 1, x: 0, transition: { duration: 0.8, ease: "easeOut" } }
};

const slideInRight = {
  hidden: { opacity: 0, x: 50 },
  visible: { opacity: 1, x: 0, transition: { duration: 0.8, ease: "easeOut", delay: 0.2 } }
};

export default function Hero() {
  return (
    <section className="w-full bg-grid pb-20 pt-12 lg:pt-20 relative">
      <div className="max-w-container-max mx-auto px-gutter relative z-10">
        <div className="flex flex-col lg:flex-row items-center justify-between gap-stack-md relative z-10">
        <motion.div 
          className="w-full lg:w-1/2 relative z-20"
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-100px" }}
          variants={slideInLeft}
        >
          <motion.div variants={fadeInUp} className="inline-block border border-primary text-primary px-4 py-1 rounded-full text-xs font-bold tracking-widest uppercase mb-6 bg-surface/50 backdrop-blur-sm">
            Portfolio 2026
          </motion.div>
          <motion.h1 variants={fadeInUp} className="text-mega font-headline-lg font-bold text-on-surface leading-none mb-4 relative">
            PORTO<br/>
            
            FOLIO
          </motion.h1>
          <motion.div variants={fadeInUp} className="glass-panel p-6 md:p-8 rounded-xl mt-8 relative ml-0 md:ml-8 z-30">
            <span className="material-symbols-outlined text-primary text-3xl md:text-4xl mb-4">format_quote</span>
            <p className="font-headline-md font-semibold text-xl md:text-headline-md text-primary-container italic mb-6">
              "I step forward with faith, not fear."
            </p>
            <div className="flex flex-wrap gap-2">
              <span className="bg-light-blue-accent text-primary px-3 py-1 rounded-full text-xs font-bold tracking-wider">PUBLIC SPEAKING</span>
              <span className="bg-light-blue-accent text-primary px-3 py-1 rounded-full text-xs font-bold tracking-wider">PR</span>
              <span className="bg-light-blue-accent text-primary px-3 py-1 rounded-full text-xs font-bold tracking-wider">SPONSORSHIP</span>
            </div>
          </motion.div>
        </motion.div>
        <motion.div 
          className="w-full lg:w-1/2 relative flex justify-center items-center min-h-[400px] lg:min-h-[600px] mt-8 lg:mt-0"
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-100px" }}
          variants={slideInRight}
        >
          
          <div className="relative z-10 w-full max-w-md lg:max-w-lg paper-edge p-4 rotated-card-2">
            <img 
              alt="Naomi pointing forward energetically" 
              className="w-full h-auto object-cover" 
              src="https://lh3.googleusercontent.com/aida-public/AB6AXuDUvpc9-3gNTTXDzr-Y2Y-GD4LhzdZsg2v8uc9XhFxA17wBAwiAgsC64j9gFiFdm7OwXkPxxxCSeiNZePkOiGBGQ9doIu-4D0LdQLo4oKLqAFCBmQPX-fT4dY7J2QDBLqzs6XArNzPP-e9iI-_KWdKYQgrj-HzrL-nEbKSv5aITn_XCLNEDQx4CfPYQFe-yAOg6ifX58ranCLJ3-ozLpb66nMhs5Ns7pxKFAW-75sh2HBZYEC3eBp2D7zSyXJ6qcOo1uLW6npL4zXQ" 
            />
            <motion.div 
              initial={{ scale: 0, rotate: 12 }}
              whileInView={{ scale: 1, rotate: 12 }}
              transition={{ delay: 0.6, type: "spring" }}
              viewport={{ once: true }}
              className="absolute -bottom-4 -right-4 md:-bottom-6 md:-right-6 bg-primary text-on-primary p-4 rounded-full shadow-xl flex items-center justify-center w-20 h-20 md:w-24 md:h-24 rotate-12"
            >
              <span className="text-center text-xs font-bold uppercase tracking-widest leading-tight">Let's<br />Go</span>
            </motion.div>
          </div>
          {/* Decorative elements */}
          <div className="absolute top-10 left-10 w-24 h-24 border border-outline-variant rounded-full opacity-50 z-0"></div>
          <div className="absolute bottom-20 -left-10 text-outline-variant font-mono text-sm transform -rotate-90 origin-bottom-left tracking-widest z-0">VOL. 01 / EDITION</div>
        </motion.div>
      </div>
      </div>
    </section>
  );
}
