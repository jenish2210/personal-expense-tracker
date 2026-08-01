import React from 'react';
import { Calendar } from 'lucide-react';
import { MONTH_LIST } from '../utils/formatters';

const MonthDropdown = ({ selectedMonth, onChange }) => {
  return (
    <div className="relative flex items-center">
      <div className="absolute left-3 pointer-events-none text-indigo-500 dark:text-indigo-400">
        <Calendar className="w-4 h-4" />
      </div>
      <select
        value={selectedMonth}
        onChange={(e) => onChange(e.target.value)}
        className="pl-9 pr-8 py-2.5 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-xl text-sm font-semibold text-slate-800 dark:text-slate-200 focus:outline-none focus:ring-2 focus:ring-indigo-500 shadow-xs hover:border-slate-300 dark:hover:border-slate-600 transition-colors cursor-pointer appearance-none"
      >
        {MONTH_LIST.map((m) => (
          <option key={m} value={m} className="bg-white dark:bg-slate-800 text-slate-800 dark:text-slate-200">
            {m}
          </option>
        ))}
      </select>
      <div className="absolute right-3 pointer-events-none text-slate-400">
        <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
        </svg>
      </div>
    </div>
  );
};

export default MonthDropdown;
