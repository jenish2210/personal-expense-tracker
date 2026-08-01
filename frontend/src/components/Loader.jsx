import React from 'react';
import { Loader2 } from 'lucide-react';

const Loader = ({ fullScreen = false, text = "Loading..." }) => {
  if (fullScreen) {
    return (
      <div className="fixed inset-0 z-50 flex flex-col items-center justify-center bg-slate-900/60 backdrop-blur-sm">
        <Loader2 className="w-12 h-12 text-indigo-500 animate-spin mb-3" />
        <p className="text-white font-medium text-sm tracking-wide">{text}</p>
      </div>
    );
  }

  return (
    <div className="flex flex-col items-center justify-center p-8">
      <Loader2 className="w-8 h-8 text-indigo-600 dark:text-indigo-400 animate-spin mb-2" />
      <span className="text-xs text-slate-500 dark:text-slate-400">{text}</span>
    </div>
  );
};

export default Loader;
