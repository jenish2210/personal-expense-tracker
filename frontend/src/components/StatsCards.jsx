import React from 'react';
import { DollarSign, CreditCard, Hash, PieChart } from 'lucide-react';
import { formatCurrency } from '../utils/formatters';

const StatsCards = ({ totalAmount, totalCount, categoryBreakdown, selectedMonth }) => {
  const avgExpense = totalCount > 0 ? totalAmount / totalCount : 0;
  
  const topCategory = categoryBreakdown && categoryBreakdown.length > 0
    ? [...categoryBreakdown].sort((a, b) => b.amount - a.amount)[0]
    : { category: 'N/A', amount: 0 };

  const cards = [
    {
      title: `${selectedMonth} Total`,
      value: formatCurrency(totalAmount),
      sub: 'Cached in Redis',
      icon: <DollarSign className="w-6 h-6 text-indigo-600 dark:text-indigo-400" />,
      bg: 'from-indigo-500/10 to-purple-500/10 border-indigo-500/20'
    },
    {
      title: 'Average Expense',
      value: formatCurrency(avgExpense),
      sub: 'Per transaction',
      icon: <CreditCard className="w-6 h-6 text-emerald-600 dark:text-emerald-400" />,
      bg: 'from-emerald-500/10 to-teal-500/10 border-emerald-500/20'
    },
    {
      title: 'Transactions',
      value: totalCount,
      sub: 'Recorded items',
      icon: <Hash className="w-6 h-6 text-amber-600 dark:text-amber-400" />,
      bg: 'from-amber-500/10 to-orange-500/10 border-amber-500/20'
    },
    {
      title: 'Top Category',
      value: topCategory.category,
      sub: topCategory.amount ? formatCurrency(topCategory.amount) : 'No expenses',
      icon: <PieChart className="w-6 h-6 text-rose-600 dark:text-rose-400" />,
      bg: 'from-rose-500/10 to-pink-500/10 border-rose-500/20'
    }
  ];

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      {cards.map((card, idx) => (
        <div 
          key={idx}
          className={`p-5 rounded-2xl bg-gradient-to-br ${card.bg} bg-white dark:bg-slate-800 border border-slate-200/80 dark:border-slate-700/60 shadow-xs hover:shadow-md transition-shadow`}
        >
          <div className="flex items-center justify-between mb-3">
            <span className="text-xs font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider">
              {card.title}
            </span>
            <div className="p-2.5 rounded-xl bg-white dark:bg-slate-700 shadow-xs">
              {card.icon}
            </div>
          </div>
          <div className="text-2xl font-extrabold text-slate-900 dark:text-slate-100 tracking-tight">
            {card.value}
          </div>
          <p className="text-[11px] font-medium text-slate-500 dark:text-slate-400 mt-1">
            {card.sub}
          </p>
        </div>
      ))}
    </div>
  );
};

export default StatsCards;
