import React from 'react';
import { Instagram, Mail, MessageCircle, ArrowUpRight } from 'lucide-react';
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

export default function Footer() {
  return (
    <footer className="relative -mt-16 bg-inverse-surface text-surface overflow-hidden pt-24 pb-8 rounded-t-[3rem] shadow-[0_0_40px_rgba(0,0,0,0.5)] z-20">
      {/* Decorative background glows */}
      <div className="absolute top-0 right-0 w-96 h-96 bg-primary/10 rounded-full blur-3xl -z-10 translate-x-1/2 -translate-y-1/2"></div>
      <div className="absolute bottom-0 left-0 w-64 h-64 bg-secondary/10 rounded-full blur-3xl -z-10 -translate-x-1/2 translate-y-1/2"></div>
      
      <div className="max-w-container-max mx-auto px-gutter relative z-10">
        
        <motion.div 
          className="grid grid-cols-1 lg:grid-cols-2 gap-16 mb-24"
          initial="hidden"
          whileInView="visible"
          viewport={{ once: true, margin: "-50px" }}
          variants={staggerContainer}
        >
          {/* Left Column - CTA */}
          <motion.div variants={fadeInUp} className="flex flex-col">
            <h3 className="font-headline-lg font-semibold text-4xl sm:text-5xl md:text-6xl lg:text-7xl mb-6">Let's work <br/><span className="text-secondary italic">naomi.</span></h3>
            <p className="font-body-md text-surface/70 max-w-sm mb-10 text-lg">
              Available for speaking engagements, PR consulting, and event management. Let's create something impactful.
            </p>
            <a href="mailto:naomiputri1701@gmail.com" className="inline-flex items-center gap-2 bg-surface text-inverse-surface px-8 py-4 w-max rounded-full font-label-md font-semibold text-sm hover:scale-105 transition-transform">
              GET IN TOUCH <ArrowUpRight size={18} />
            </a>
          </motion.div>

          {/* Right Column - Links */}
          <motion.div variants={fadeInUp} className="flex flex-col lg:items-end justify-end gap-12 lg:gap-16">
            <div className="flex gap-6">
              <a href="https://wa.me/6289655283862" aria-label="WhatsApp" className="group flex items-center justify-center w-14 h-14 md:w-16 md:h-16 rounded-full border border-surface/20 hover:border-secondary hover:bg-secondary/10 transition-all">
                <MessageCircle size={28} className="group-hover:scale-110 group-hover:text-secondary transition-transform text-surface"/>
              </a>
              <a href="https://instagram.com/nnomips" target="_blank" rel="noopener noreferrer" aria-label="Instagram" className="group flex items-center justify-center w-14 h-14 md:w-16 md:h-16 rounded-full border border-surface/20 hover:border-secondary hover:bg-secondary/10 transition-all">
                <Instagram size={28} className="group-hover:scale-110 group-hover:text-secondary transition-transform text-surface"/>
              </a>
              <a href="mailto:naomiputri1701@gmail.com" aria-label="Email" className="group flex items-center justify-center w-14 h-14 md:w-16 md:h-16 rounded-full border border-surface/20 hover:border-secondary hover:bg-secondary/10 transition-all">
                <Mail size={28} className="group-hover:scale-110 group-hover:text-secondary transition-transform text-surface"/>
              </a>
            </div>
            
            <div className="flex flex-col lg:items-end">
              <p className="font-label-md uppercase tracking-widest text-surface/50 text-xs mb-2">Location</p>
              <p className="font-body-md text-lg">Bandung, Indonesia</p>
            </div>
          </motion.div>
        </motion.div>

        {/* Huge Typography Name */}
        <motion.div 
          initial={{ opacity: 0, y: 50 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 1, ease: "easeOut" }}
          viewport={{ once: true }}
          className="w-full border-t border-surface/20 pt-8 pb-4"
        >
          <div className="flex flex-col md:flex-row justify-between items-center gap-4 mb-12">
            <div className="font-body-md text-xs text-surface/50 tracking-wide uppercase">
               &copy; {new Date().getFullYear()} Naomi Putri.
            </div>
            <div className="font-body-md text-xs text-surface/50 flex gap-6 tracking-wide uppercase">
              <a href="#" className="hover:text-surface transition-colors">Privacy</a>
              <a href="#" className="hover:text-surface transition-colors">Terms</a>
            </div>
          </div>
          
        </motion.div>

      </div>
    </footer>
  );
}
