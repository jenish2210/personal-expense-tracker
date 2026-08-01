import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { useExpense } from '../context/ExpenseContext';
import MonthDropdown from '../components/MonthDropdown';
import StatsCards from '../components/StatsCards';
import ExpenseTable from '../components/ExpenseTable';
import ExpenseCard from '../components/ExpenseCard';
import CategoryChart from '../components/CategoryChart';
import MonthlySpendingChart from '../components/MonthlySpendingChart';
import Modal from '../components/Modal';
import AddExpense from './AddExpense';
import Toast from '../components/Toast';
import { expenseService } from '../services/expenseService';
import { triggerFileDownload } from '../utils/exportUtils';
import { Download, FileSpreadsheet, FileText, PlusCircle, Sparkles, AlertCircle } from 'lucide-react';

const Dashboard = ({ isAddModalOpen, onToggleAddModal }) => {
  const { user } = useAuth();
  const {
    selectedMonth,
    setSelectedMonth,
    categoryFilter,
    setCategoryFilter,
    search,
    setSearch,
    sortBy,
    setSortBy,
    page,
    setPage,
    totalPages,
    totalCount,
    expenses,
    totalAmount,
    categoryBreakdown,
    loading,
    refreshAll
  } = useExpense();

  const [previewExpense, setPreviewExpense] = useState(null);
  const [deleteId, setDeleteId] = useState(null);
  const [toast, setToast] = useState(null);
  const [exporting, setExporting] = useState(false);

  const handleExportCSV = async () => {
    setExporting(true);
    try {
      const blob = await expenseService.exportCSV(selectedMonth);
      triggerFileDownload(blob, `expenses_${selectedMonth}.csv`);
      setToast({ message: 'CSV export downloaded successfully!', type: 'success' });
    } catch (err) {
      setToast({ message: 'Failed to export CSV.', type: 'error' });
    } finally {
      setExporting(false);
    }
  };

  const handleExportPDF = async () => {
    setExporting(true);
    try {
      const blob = await expenseService.exportPDF(selectedMonth);
      triggerFileDownload(blob, `expenses_${selectedMonth}.pdf`);
      setToast({ message: 'PDF report downloaded successfully!', type: 'success' });
    } catch (err) {
      setToast({ message: 'Failed to export PDF.', type: 'error' });
    } finally {
      setExporting(false);
    }
  };

  const confirmDelete = async () => {
    if (!deleteId) return;
    try {
      await expenseService.deleteExpense(deleteId);
      setToast({ message: 'Expense deleted successfully!', type: 'success' });
      setDeleteId(null);
      refreshAll();
    } catch (err) {
      setToast({ message: err.message || 'Failed to delete expense.', type: 'error' });
    }
  };

  return (
    <div className="space-y-6 pb-12">
      {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}

      {/* Header Banner */}
      <div className="p-6 sm:p-8 rounded-3xl bg-gradient-to-r from-indigo-600 via-indigo-700 to-purple-800 text-white shadow-xl shadow-indigo-500/15 flex flex-col md:flex-row md:items-center justify-between gap-6 relative overflow-hidden">
        
        {/* Subtle decorative glow */}
        <div className="absolute -right-12 -bottom-12 w-64 h-64 bg-white/10 rounded-full blur-2xl pointer-events-none" />

        <div className="space-y-2 relative z-10">
          <div className="flex items-center gap-2 text-indigo-200 text-xs font-bold uppercase tracking-wider">
            <Sparkles className="w-4 h-4 text-amber-300" />
            <span>Personal Finance Overview</span>
          </div>
          <h1 className="text-2xl sm:text-3xl font-extrabold tracking-tight">
            Welcome back, {user?.name || 'User'}!
          </h1>
          <p className="text-xs sm:text-sm text-indigo-100/90 max-w-xl">
            Track your transactions, analyze category spending, and keep digital receipt backups automatically on Google Drive.
          </p>
        </div>

        {/* Actions */}
        <div className="flex flex-wrap items-center gap-3 relative z-10">
          <MonthDropdown selectedMonth={selectedMonth} onChange={setSelectedMonth} />
          
          <button
            onClick={onToggleAddModal}
            className="flex items-center gap-2 py-2.5 px-4 rounded-xl bg-white text-indigo-600 hover:bg-slate-50 font-bold text-sm shadow-md transition-all active:scale-95"
          >
            <PlusCircle className="w-4 h-4" />
            <span>Add Expense</span>
          </button>
        </div>

      </div>

      {/* Statistics Cards */}
      <StatsCards
        totalAmount={totalAmount}
        totalCount={totalCount}
        categoryBreakdown={categoryBreakdown}
        selectedMonth={selectedMonth}
      />

      {/* Charts Section */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        
        {/* Category Breakdown Chart */}
        <div className="p-6 bg-white dark:bg-slate-800 rounded-3xl border border-slate-200/80 dark:border-slate-700/60 shadow-xs space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-base font-extrabold text-slate-900 dark:text-slate-100">
              Category Breakdown ({selectedMonth})
            </h3>
            <span className="text-xs text-slate-500">Distribution %</span>
          </div>
          <CategoryChart data={categoryBreakdown} />
        </div>

        {/* Monthly Category Spending */}
        <div className="p-6 bg-white dark:bg-slate-800 rounded-3xl border border-slate-200/80 dark:border-slate-700/60 shadow-xs space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-base font-extrabold text-slate-900 dark:text-slate-100">
              Monthly Category Spending
            </h3>
            <span className="text-xs text-slate-500">Amount ($)</span>
          </div>
          <MonthlySpendingChart data={categoryBreakdown} />
        </div>

      </div>

      {/* Expense List Section */}
      <div className="space-y-4">
        
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div>
            <h3 className="text-lg font-extrabold text-slate-900 dark:text-slate-100">
              Recent Expenses
            </h3>
            <p className="text-xs text-slate-500 dark:text-slate-400">
              Manage and search your expense entries for {selectedMonth}
            </p>
          </div>

          {/* Export Buttons */}
          <div className="flex items-center gap-2">
            <button
              onClick={handleExportCSV}
              disabled={exporting}
              className="flex items-center gap-1.5 px-3 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:bg-slate-50 dark:hover:bg-slate-700/60 text-slate-700 dark:text-slate-200 text-xs font-bold rounded-xl shadow-xs transition-colors"
            >
              <FileSpreadsheet className="w-4 h-4 text-emerald-500" />
              <span>Export CSV</span>
            </button>
            <button
              onClick={handleExportPDF}
              disabled={exporting}
              className="flex items-center gap-1.5 px-3 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 hover:bg-slate-50 dark:hover:bg-slate-700/60 text-slate-700 dark:text-slate-200 text-xs font-bold rounded-xl shadow-xs transition-colors"
            >
              <FileText className="w-4 h-4 text-rose-500" />
              <span>Export PDF</span>
            </button>
          </div>
        </div>

        {/* Desktop Table View */}
        <div className="hidden md:block">
          <ExpenseTable
            expenses={expenses}
            loading={loading}
            search={search}
            onSearchChange={setSearch}
            categoryFilter={categoryFilter}
            onCategoryFilterChange={setCategoryFilter}
            sortBy={sortBy}
            onSortByChange={setSortBy}
            page={page}
            totalPages={totalPages}
            totalCount={totalCount}
            onPageChange={setPage}
            onViewReceipt={(expense) => setPreviewExpense(expense)}
            onDeleteExpense={(id) => setDeleteId(id)}
          />
        </div>

        {/* Mobile Cards View */}
        <div className="md:hidden space-y-3">
          {loading ? (
            <p className="text-center text-xs text-slate-400 py-8">Loading expenses...</p>
          ) : expenses.length === 0 ? (
            <p className="text-center text-xs text-slate-400 py-8">No expenses found.</p>
          ) : (
            expenses.map((exp) => (
              <ExpenseCard
                key={exp.id || exp._id}
                expense={exp}
                onViewReceipt={(expense) => setPreviewExpense(expense)}
                onDeleteExpense={(id) => setDeleteId(id)}
              />
            ))
          )}
        </div>

      </div>

      {/* Add Expense Modal */}
      <Modal
        isOpen={isAddModalOpen}
        onClose={onToggleAddModal}
        title="Add New Expense Record"
        maxWidth="max-w-lg"
      >
        <AddExpense onSuccess={onToggleAddModal} inModal={true} />
      </Modal>

      {/* Preview Receipt Modal */}
      <Modal
        isOpen={!!previewExpense}
        onClose={() => setPreviewExpense(null)}
        title={`Receipt: ${previewExpense?.receipt_name || 'Receipt View'}`}
        maxWidth="max-w-2xl"
      >
        {previewExpense && (
          <div className="space-y-4">
            <div className="flex items-center justify-between text-xs font-semibold text-slate-500 pb-3 border-b">
              <span>Category: {previewExpense.category}</span>
              <span>Amount: ${previewExpense.amount}</span>
            </div>
            
            <div className="bg-slate-100 dark:bg-slate-900 rounded-xl p-4 flex items-center justify-center min-h-[300px]">
              {previewExpense.receipt_name?.endsWith('.pdf') ? (
                <iframe
                  src={previewExpense.receipt_view_link}
                  title="Receipt Preview"
                  className="w-full h-96 rounded-lg border border-slate-300 dark:border-slate-700"
                />
              ) : (
                <img
                  src={previewExpense.receipt_view_link}
                  alt="Receipt Preview"
                  className="max-h-96 object-contain rounded-lg shadow-md"
                />
              )}
            </div>

            <div className="flex justify-end gap-2 pt-2">
              <a
                href={previewExpense.receipt_download_link}
                target="_blank"
                rel="noreferrer"
                className="flex items-center gap-2 px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl text-xs font-bold shadow-xs"
              >
                <Download className="w-4 h-4" />
                <span>Download Document</span>
              </a>
            </div>
          </div>
        )}
      </Modal>

      {/* Delete Confirmation Modal */}
      <Modal
        isOpen={!!deleteId}
        onClose={() => setDeleteId(null)}
        title="Confirm Expense Deletion"
        maxWidth="max-w-sm"
      >
        <div className="space-y-4">
          <div className="flex items-center gap-3 text-rose-600 bg-rose-50 dark:bg-rose-950/40 p-3 rounded-xl border border-rose-200 dark:border-rose-800">
            <AlertCircle className="w-6 h-6 shrink-0" />
            <p className="text-xs font-semibold">This will permanently delete the expense record and remove its receipt from Google Drive.</p>
          </div>
          <div className="flex items-center justify-end gap-3 pt-2">
            <button
              onClick={() => setDeleteId(null)}
              className="px-4 py-2 bg-slate-100 dark:bg-slate-700 text-slate-700 dark:text-slate-300 rounded-xl text-xs font-bold hover:bg-slate-200"
            >
              Cancel
            </button>
            <button
              onClick={confirmDelete}
              className="px-4 py-2 bg-rose-600 text-white rounded-xl text-xs font-bold hover:bg-rose-700 shadow-md"
            >
              Delete Expense
            </button>
          </div>
        </div>
      </Modal>

    </div>
  );
};

export default Dashboard;
