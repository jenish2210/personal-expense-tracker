import React from 'react';
import { Eye, Download, Trash2, Search, ArrowUpDown, ChevronLeft, ChevronRight, FileText } from 'lucide-react';
import { formatCurrency, formatDate, CATEGORY_COLORS } from '../utils/formatters';

const ExpenseTable = ({
  expenses,
  loading,
  search,
  onSearchChange,
  categoryFilter,
  onCategoryFilterChange,
  sortBy,
  onSortByChange,
  page,
  totalPages,
  totalCount,
  onPageChange,
  onViewReceipt,
  onDeleteExpense
}) => {
  return (
    <div className="bg-white dark:bg-slate-800 rounded-2xl border border-slate-200/80 dark:border-slate-700/60 shadow-xs overflow-hidden">
      
      {/* Table Controls Header */}
      <div className="p-4 sm:p-5 border-b border-slate-100 dark:border-slate-700/60 flex flex-col md:flex-row gap-4 items-center justify-between">
        
        {/* Search */}
        <div className="relative w-full md:w-72">
          <Search className="w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400" />
          <input
            type="text"
            value={search}
            onChange={(e) => onSearchChange(e.target.value)}
            placeholder="Search notes or category..."
            className="w-full pl-10 pr-4 py-2 bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-700 rounded-xl text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 text-slate-800 dark:text-slate-200"
          />
        </div>

        {/* Filters & Sorting */}
        <div className="flex flex-wrap items-center gap-3 w-full md:w-auto justify-end">
          
          {/* Category Filter */}
          <select
            value={categoryFilter}
            onChange={(e) => onCategoryFilterChange(e.target.value)}
            className="px-3 py-2 bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-700 rounded-xl text-xs font-semibold text-slate-700 dark:text-slate-300 focus:outline-none focus:ring-2 focus:ring-indigo-500"
          >
            <option value="">All Categories</option>
            <option value="Food">Food</option>
            <option value="Travel">Travel</option>
            <option value="Medical">Medical</option>
            <option value="Shopping">Shopping</option>
            <option value="Bills">Bills</option>
            <option value="Other">Other</option>
          </select>

          {/* Sort By */}
          <div className="flex items-center gap-1.5 bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-700 px-3 py-2 rounded-xl">
            <ArrowUpDown className="w-3.5 h-3.5 text-slate-400" />
            <select
              value={sortBy}
              onChange={(e) => onSortByChange(e.target.value)}
              className="bg-transparent text-xs font-semibold text-slate-700 dark:text-slate-300 focus:outline-none cursor-pointer"
            >
              <option value="newest" className="dark:bg-slate-800">Newest First</option>
              <option value="oldest" className="dark:bg-slate-800">Oldest First</option>
              <option value="highest" className="dark:bg-slate-800">Highest Amount</option>
              <option value="lowest" className="dark:bg-slate-800">Lowest Amount</option>
            </select>
          </div>

        </div>
      </div>

      {/* Table */}
      <div className="overflow-x-auto">
        <table className="w-full text-left border-collapse">
          <thead>
            <tr className="bg-slate-50/80 dark:bg-slate-900/50 text-[11px] font-extrabold uppercase tracking-wider text-slate-500 dark:text-slate-400 border-b border-slate-100 dark:border-slate-700/60">
              <th className="py-3.5 px-5">Date</th>
              <th className="py-3.5 px-5">Category</th>
              <th className="py-3.5 px-5">Notes</th>
              <th className="py-3.5 px-5 text-right">Amount</th>
              <th className="py-3.5 px-5 text-center">Receipt</th>
              <th className="py-3.5 px-5 text-right">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100 dark:divide-slate-700/40 text-sm">
            {loading ? (
              <tr>
                <td colSpan="6" className="py-12 text-center text-slate-400">
                  Loading expenses...
                </td>
              </tr>
            ) : expenses.length === 0 ? (
              <tr>
                <td colSpan="6" className="py-12 text-center text-slate-400">
                  No expense records found.
                </td>
              </tr>
            ) : (
              expenses.map((expense) => {
                const categoryColor = CATEGORY_COLORS[expense.category] || '#6B7280';
                return (
                  <tr key={expense.id || expense._id} className="hover:bg-slate-50/50 dark:hover:bg-slate-700/30 transition-colors">
                    <td className="py-4 px-5 font-semibold text-slate-700 dark:text-slate-300 whitespace-nowrap">
                      {formatDate(expense.expense_date)}
                    </td>
                    <td className="py-4 px-5 whitespace-nowrap">
                      <span 
                        className="inline-flex items-center px-2.5 py-1 rounded-full text-xs font-bold text-white shadow-2xs"
                        style={{ backgroundColor: categoryColor }}
                      >
                        {expense.category}
                      </span>
                    </td>
                    <td className="py-4 px-5 max-w-xs text-slate-600 dark:text-slate-400 truncate">
                      {expense.notes || '-'}
                    </td>
                    <td className="py-4 px-5 text-right font-extrabold text-slate-900 dark:text-slate-100 whitespace-nowrap">
                      {formatCurrency(expense.amount)}
                    </td>
                    <td className="py-4 px-5 text-center whitespace-nowrap">
                      {expense.receipt_name ? (
                        <span className="inline-flex items-center gap-1 text-xs font-medium text-indigo-600 dark:text-indigo-400 bg-indigo-50 dark:bg-indigo-950/50 px-2.5 py-1 rounded-lg">
                          <FileText className="w-3.5 h-3.5" />
                          <span className="max-w-[100px] truncate">{expense.receipt_name}</span>
                        </span>
                      ) : '-'}
                    </td>
                    <td className="py-4 px-5 text-right whitespace-nowrap">
                      <div className="flex items-center justify-end gap-1.5">
                        <button
                          onClick={() => onViewReceipt(expense)}
                          className="p-2 text-slate-500 hover:text-indigo-600 dark:text-slate-400 dark:hover:text-indigo-400 hover:bg-slate-100 dark:hover:bg-slate-700 rounded-lg transition-colors"
                          title="View Receipt"
                        >
                          <Eye className="w-4 h-4" />
                        </button>
                        <a
                          href={expense.receipt_download_link || `/api/v1/files/download/${expense.id || expense._id}`}
                          target="_blank"
                          rel="noreferrer"
                          className="p-2 text-slate-500 hover:text-emerald-600 dark:text-slate-400 dark:hover:text-emerald-400 hover:bg-slate-100 dark:hover:bg-slate-700 rounded-lg transition-colors"
                          title="Download Receipt"
                        >
                          <Download className="w-4 h-4" />
                        </a>
                        <button
                          onClick={() => onDeleteExpense(expense.id || expense._id)}
                          className="p-2 text-slate-500 hover:text-rose-600 dark:text-slate-400 dark:hover:text-rose-400 hover:bg-slate-100 dark:hover:bg-slate-700 rounded-lg transition-colors"
                          title="Delete Expense"
                        >
                          <Trash2 className="w-4 h-4" />
                        </button>
                      </div>
                    </td>
                  </tr>
                );
              })
            )}
          </tbody>
        </table>
      </div>

      {/* Pagination Footer */}
      <div className="p-4 border-t border-slate-100 dark:border-slate-700/60 flex items-center justify-between">
        <span className="text-xs text-slate-500 dark:text-slate-400">
          Showing <span className="font-semibold text-slate-700 dark:text-slate-300">{expenses.length}</span> of{' '}
          <span className="font-semibold text-slate-700 dark:text-slate-300">{totalCount}</span> items
        </span>

        <div className="flex items-center gap-2">
          <button
            disabled={page <= 1}
            onClick={() => onPageChange(page - 1)}
            className="p-2 border border-slate-200 dark:border-slate-700 rounded-xl text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-40 disabled:cursor-not-allowed transition-colors"
          >
            <ChevronLeft className="w-4 h-4" />
          </button>
          <span className="text-xs font-bold text-slate-700 dark:text-slate-300 px-2">
            Page {page} of {totalPages}
          </span>
          <button
            disabled={page >= totalPages}
            onClick={() => onPageChange(page + 1)}
            className="p-2 border border-slate-200 dark:border-slate-700 rounded-xl text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-40 disabled:cursor-not-allowed transition-colors"
          >
            <ChevronRight className="w-4 h-4" />
          </button>
        </div>
      </div>

    </div>
  );
};

export default ExpenseTable;
