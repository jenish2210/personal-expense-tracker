import React from 'react';
import { Eye, Download, Trash2, Calendar, FileText } from 'lucide-react';
import { formatCurrency, formatDate, CATEGORY_COLORS } from '../utils/formatters';

const ExpenseCard = ({ expense, onViewReceipt, onDeleteExpense }) => {
  const categoryColor = CATEGORY_COLORS[expense.category] || '#6B7280';

  return (
    <div className="p-4 bg-white dark:bg-slate-800 rounded-2xl border border-slate-200/80 dark:border-slate-700/60 shadow-xs space-y-3">
      <div className="flex items-center justify-between">
        <span 
          className="inline-flex items-center px-2.5 py-1 rounded-full text-xs font-bold text-white shadow-2xs"
          style={{ backgroundColor: categoryColor }}
        >
          {expense.category}
        </span>
        <span className="text-lg font-extrabold text-slate-900 dark:text-slate-100">
          {formatCurrency(expense.amount)}
        </span>
      </div>

      <div className="flex items-center gap-2 text-xs text-slate-500 dark:text-slate-400">
        <Calendar className="w-3.5 h-3.5" />
        <span>{formatDate(expense.expense_date)}</span>
      </div>

      {expense.notes && (
        <p className="text-xs text-slate-600 dark:text-slate-300 bg-slate-50 dark:bg-slate-900/50 p-2.5 rounded-xl border border-slate-100 dark:border-slate-800">
          {expense.notes}
        </p>
      )}

      <div className="flex items-center justify-between pt-2 border-t border-slate-100 dark:border-slate-700/50">
        <div className="flex items-center gap-1.5 text-xs text-indigo-600 dark:text-indigo-400 truncate max-w-[150px]">
          <FileText className="w-3.5 h-3.5 shrink-0" />
          <span className="truncate">{expense.receipt_name || 'Receipt'}</span>
        </div>

        <div className="flex items-center gap-1">
          <button
            onClick={() => onViewReceipt(expense)}
            className="p-2 text-slate-500 hover:text-indigo-600 dark:text-slate-400 dark:hover:text-indigo-400 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700"
          >
            <Eye className="w-4 h-4" />
          </button>
          <a
            href={expense.receipt_download_link || `/api/v1/files/download/${expense.id || expense._id}`}
            target="_blank"
            rel="noreferrer"
            className="p-2 text-slate-500 hover:text-emerald-600 dark:text-slate-400 dark:hover:text-emerald-400 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700"
          >
            <Download className="w-4 h-4" />
          </a>
          <button
            onClick={() => onDeleteExpense(expense.id || expense._id)}
            className="p-2 text-slate-500 hover:text-rose-600 dark:text-slate-400 dark:hover:text-rose-400 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700"
          >
            <Trash2 className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
};

export default ExpenseCard;
