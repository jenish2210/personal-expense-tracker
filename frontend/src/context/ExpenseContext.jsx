import React, { createContext, useContext, useState, useEffect, useCallback } from 'react';
import { expenseService } from '../services/expenseService';
import { MONTH_LIST } from '../utils/formatters';

const ExpenseContext = createContext();

export const ExpenseProvider = ({ children }) => {
  const currentMonthName = MONTH_LIST[new Date().getMonth()];
  const [selectedMonth, setSelectedMonth] = useState(currentMonthName);
  const [categoryFilter, setCategoryFilter] = useState('');
  const [search, setSearch] = useState('');
  const [sortBy, setSortBy] = useState('newest');
  const [page, setPage] = useState(1);
  const pageSize = 8;

  const [expenses, setExpenses] = useState([]);
  const [totalCount, setTotalCount] = useState(0);
  const [totalPages, setTotalPages] = useState(1);
  const [totalAmount, setTotalAmount] = useState(0);
  const [categoryBreakdown, setCategoryBreakdown] = useState([]);
  const [loading, setLoading] = useState(false);

  const fetchExpenses = useCallback(async () => {
    setLoading(true);
    try {
      const res = await expenseService.getExpenses({
        month: selectedMonth,
        category: categoryFilter,
        search,
        sort_by: sortBy,
        page,
        page_size: pageSize,
      });

      if (res.data) {
        setExpenses(res.data.items || []);
        setTotalCount(res.data.total_count || 0);
        setTotalPages(res.data.total_pages || 1);
        setTotalAmount(res.data.total_amount || 0);
      }
    } catch (err) {
      console.error('Failed to fetch expenses:', err);
    } finally {
      setLoading(false);
    }
  }, [selectedMonth, categoryFilter, search, sortBy, page]);

  const fetchTotals = useCallback(async () => {
    try {
      const res = await expenseService.getExpenseTotal(selectedMonth);
      if (res.data) {
        setTotalAmount(res.data.total_amount || 0);
        setCategoryBreakdown(res.data.category_breakdown || []);
      }
    } catch (err) {
      console.error('Failed to fetch expense totals:', err);
    }
  }, [selectedMonth]);

  useEffect(() => {
    fetchExpenses();
    fetchTotals();
  }, [fetchExpenses, fetchTotals]);

  const changeMonth = (month) => {
    setSelectedMonth(month);
    setPage(1);
  };

  const refreshAll = () => {
    fetchExpenses();
    fetchTotals();
  };

  return (
    <ExpenseContext.Provider value={{
      selectedMonth,
      setSelectedMonth: changeMonth,
      categoryFilter,
      setCategoryFilter: (cat) => { setCategoryFilter(cat); setPage(1); },
      search,
      setSearch: (s) => { setSearch(s); setPage(1); },
      sortBy,
      setSortBy,
      page,
      setPage,
      pageSize,
      expenses,
      totalCount,
      totalPages,
      totalAmount,
      categoryBreakdown,
      loading,
      refreshExpenses: fetchExpenses,
      refreshTotals: fetchTotals,
      refreshAll
    }}>
      {children}
    </ExpenseContext.Provider>
  );
};

export const useExpense = () => useContext(ExpenseContext);
