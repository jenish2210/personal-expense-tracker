import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { authService } from '../services/authService';
import { formatCurrency, CATEGORY_COLORS } from '../utils/formatters';
import { User, Mail, DollarSign, Calendar, ShieldCheck, PieChart, Sparkles } from 'lucide-react';
import Loader from '../components/Loader';

const Profile = () => {
  const { user } = useAuth();
  const [profileData, setProfileData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchProfile = async () => {
      try {
        const res = await authService.getUserProfile();
        if (res.data) {
          setProfileData(res.data);
        }
      } catch (err) {
        console.error('Failed to fetch user profile:', err);
      } finally {
        setLoading(false);
      }
    };
    fetchProfile();
  }, []);

  if (loading) return <Loader text="Loading profile details..." />;

  const currentTotal = profileData?.current_month_total || 0;
  const breakdown = profileData?.category_breakdown || [];

  return (
    <div className="max-w-4xl mx-auto space-y-6 pb-12">
      
      {/* Header Profile Card */}
      <div className="p-8 rounded-3xl bg-white dark:bg-slate-800 border border-slate-200/80 dark:border-slate-700/60 shadow-xs flex flex-col sm:flex-row items-center gap-6 relative overflow-hidden">
        <div className="w-20 h-20 rounded-full bg-gradient-to-tr from-indigo-500 via-indigo-600 to-purple-600 text-white font-extrabold text-3xl flex items-center justify-center shadow-lg shadow-indigo-500/25 ring-4 ring-indigo-500/10">
          {profileData?.name ? profileData.name.charAt(0).toUpperCase() : 'U'}
        </div>

        <div className="space-y-1.5 text-center sm:text-left">
          <div className="flex items-center justify-center sm:justify-start gap-2">
            <h1 className="text-2xl font-extrabold text-slate-900 dark:text-slate-100">{profileData?.name || user?.name}</h1>
            <span className="inline-flex items-center gap-1 text-[10px] uppercase font-bold text-emerald-600 bg-emerald-50 dark:bg-emerald-950/60 px-2 py-0.5 rounded-full border border-emerald-200 dark:border-emerald-800">
              <ShieldCheck className="w-3 h-3" />
              Verified User
            </span>
          </div>
          <div className="flex items-center justify-center sm:justify-start gap-2 text-xs font-semibold text-slate-500 dark:text-slate-400">
            <Mail className="w-4 h-4 text-indigo-500" />
            <span>{profileData?.email || user?.email}</span>
          </div>
        </div>
      </div>

      {/* Monthly Total & Stat Card */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
        <div className="p-6 rounded-3xl bg-gradient-to-br from-indigo-600 to-purple-700 text-white shadow-xl shadow-indigo-500/15 space-y-3">
          <div className="flex items-center justify-between">
            <span className="text-xs font-bold uppercase tracking-wider text-indigo-200">
              Current Month Total ({profileData?.current_month})
            </span>
            <DollarSign className="w-6 h-6 text-indigo-200" />
          </div>
          <div className="text-3xl font-extrabold tracking-tight">
            {formatCurrency(currentTotal)}
          </div>
          <p className="text-xs text-indigo-100/90">
            Automatically cached in Redis & recalculated upon every transaction change.
          </p>
        </div>

        <div className="p-6 rounded-3xl bg-white dark:bg-slate-800 border border-slate-200/80 dark:border-slate-700/60 shadow-xs space-y-3">
          <div className="flex items-center justify-between">
            <span className="text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Account Security
            </span>
            <ShieldCheck className="w-6 h-6 text-emerald-500" />
          </div>
          <p className="text-sm font-bold text-slate-800 dark:text-slate-200">
            Passwordless Email OTP Authentication
          </p>
          <p className="text-xs text-slate-500 dark:text-slate-400">
            Sessions validated via Redis JWT tokens. Log out explicitly to terminate sessions.
          </p>
        </div>
      </div>

      {/* Category Breakdown Breakdown Summary */}
      <div className="p-6 rounded-3xl bg-white dark:bg-slate-800 border border-slate-200/80 dark:border-slate-700/60 shadow-xs space-y-4">
        <div className="flex items-center justify-between">
          <h3 className="text-base font-extrabold text-slate-900 dark:text-slate-100 flex items-center gap-2">
            <PieChart className="w-5 h-5 text-indigo-500" />
            <span>Category Spending Breakdown ({profileData?.current_month})</span>
          </h3>
        </div>

        {breakdown.length === 0 ? (
          <p className="text-xs text-slate-400 py-4 text-center">No expense records found for this month.</p>
        ) : (
          <div className="space-y-3">
            {breakdown.map((item) => {
              const color = CATEGORY_COLORS[item.category] || '#6B7280';
              return (
                <div key={item.category} className="space-y-1.5">
                  <div className="flex justify-between text-xs font-bold text-slate-700 dark:text-slate-300">
                    <span className="flex items-center gap-2">
                      <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: color }} />
                      {item.category}
                    </span>
                    <span>{formatCurrency(item.amount)} ({item.percentage}%)</span>
                  </div>
                  <div className="w-full h-2 bg-slate-100 dark:bg-slate-700 rounded-full overflow-hidden">
                    <div
                      className="h-full rounded-full transition-all duration-500"
                      style={{ width: `${item.percentage}%`, backgroundColor: color }}
                    />
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </div>

    </div>
  );
};

export default Profile;
