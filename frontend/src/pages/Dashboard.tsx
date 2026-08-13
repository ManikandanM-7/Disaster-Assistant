import { useEffect, useState } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, LineChart, Line, ScatterChart, Scatter, Legend } from 'recharts';
import { getDashboardData, type DashboardData } from '../lib/api';
import { Loader2, Database, TrendingUp, Users, Clock } from 'lucide-react';

const COLORS = ['#ef4444','#f97316','#f59e0b','#10b981','#3b82f6','#8b5cf6','#ec4899','#06b6d4'];

export default function Dashboard() {
  const [data, setData] = useState<DashboardData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    getDashboardData().then(setData).catch(() => setError('Failed to load dashboard data.')).finally(() => setLoading(false));
  }, []);

  if (loading) return (
    <div className="flex items-center justify-center min-h-[60vh]">
      <div className="text-center">
        <Loader2 className="w-8 h-8 animate-spin text-accent mx-auto mb-3" />
        <p className="text-text-secondary">Loading analytics...</p>
      </div>
    </div>
  );
  if (error) return <div className="text-center py-20 text-accent">{error}</div>;
  if (!data) return null;

  const { stats, charts_data } = data;

  return (
    <div className="max-w-7xl mx-auto px-6 py-10">
      <div className="mb-8">
        <h1 className="section-title text-4xl mb-2">Analytics Dashboard</h1>
        <p className="text-text-secondary">Real-time disaster data analysis and trend visualization</p>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
        {[
          { label: 'Total Records', value: stats.total_disasters, icon: Database, color: 'text-blue-400' },
          { label: 'Avg Severity', value: stats.avg_severity.toFixed(2), icon: TrendingUp, color: 'text-accent' },
          { label: 'Total Casualties', value: Math.round(stats.total_casualties).toLocaleString(), icon: Users, color: 'text-orange-400' },
          { label: 'Avg Response (hrs)', value: stats.avg_response_time.toFixed(1), icon: Clock, color: 'text-green-400' },
        ].map(({ label, value, icon: Icon, color }) => (
          <div key={label} className="card flex items-center gap-4">
            <div className="w-10 h-10 bg-base-surface rounded-xl flex items-center justify-center shrink-0">
              <Icon className={`w-5 h-5 ${color}`} />
            </div>
            <div>
              <p className="text-text-muted text-xs">{label}</p>
              <p className="text-xl font-bold font-display">{value}</p>
            </div>
          </div>
        ))}
      </div>

      {/* Charts Grid */}
      <div className="grid md:grid-cols-2 gap-6">
        {/* Disaster Frequency */}
        {charts_data.disaster_frequency && (
          <div className="card">
            <h3 className="font-semibold mb-4">Disaster Frequency by Type</h3>
            <ResponsiveContainer width="100%" height={250}>
              <BarChart data={charts_data.disaster_frequency}>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a2a3d" />
                <XAxis dataKey="name" tick={{ fill: '#8888aa', fontSize: 11 }} angle={-20} textAnchor="end" height={40} />
                <YAxis tick={{ fill: '#8888aa', fontSize: 11 }} />
                <Tooltip contentStyle={{ background: '#1a1a26', border: '1px solid #2a2a3d', borderRadius: '12px' }} />
                <Bar dataKey="value" radius={[4,4,0,0]}>
                  {charts_data.disaster_frequency.map((_: any, i: number) => <Cell key={i} fill={COLORS[i % COLORS.length]} />)}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>
        )}

        {/* Severity Distribution */}
        {charts_data.severity_distribution && (
          <div className="card">
            <h3 className="font-semibold mb-4">Severity Level Distribution</h3>
            <ResponsiveContainer width="100%" height={250}>
              <PieChart>
                <Pie data={charts_data.severity_distribution} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={90} label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}>
                  {charts_data.severity_distribution.map((_: any, i: number) => <Cell key={i} fill={COLORS[i]} />)}
                </Pie>
                <Tooltip contentStyle={{ background: '#1a1a26', border: '1px solid #2a2a3d', borderRadius: '12px' }} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        )}

        {/* Avg Casualties by Type */}
        {charts_data.casualties_by_type && (
          <div className="card">
            <h3 className="font-semibold mb-4">Average Casualties by Disaster Type</h3>
            <ResponsiveContainer width="100%" height={250}>
              <BarChart data={charts_data.casualties_by_type}>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a2a3d" />
                <XAxis dataKey="name" tick={{ fill: '#8888aa', fontSize: 11 }} angle={-20} textAnchor="end" height={40} />
                <YAxis tick={{ fill: '#8888aa', fontSize: 11 }} />
                <Tooltip contentStyle={{ background: '#1a1a26', border: '1px solid #2a2a3d', borderRadius: '12px' }} />
                <Bar dataKey="casualties" fill="#ef4444" radius={[4,4,0,0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        )}

        {/* Monthly Trends */}
        {charts_data.monthly_trends && (
          <div className="card">
            <h3 className="font-semibold mb-4">Monthly Disaster Trends</h3>
            <ResponsiveContainer width="100%" height={250}>
              <LineChart data={charts_data.monthly_trends}>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a2a3d" />
                <XAxis dataKey="month" tick={{ fill: '#8888aa', fontSize: 10 }} angle={-30} textAnchor="end" height={45} />
                <YAxis tick={{ fill: '#8888aa', fontSize: 11 }} />
                <Tooltip contentStyle={{ background: '#1a1a26', border: '1px solid #2a2a3d', borderRadius: '12px' }} />
                <Line type="monotone" dataKey="count" stroke="#ef4444" strokeWidth={2} dot={{ fill: '#ef4444', r: 4 }} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        )}

        {/* Scatter Plot */}
        {charts_data.economic_scatter && (
          <div className="card md:col-span-2">
            <h3 className="font-semibold mb-4">Casualties vs Economic Loss</h3>
            <ResponsiveContainer width="100%" height={280}>
              <ScatterChart>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a2a3d" />
                <XAxis dataKey="casualties" name="Casualties" tick={{ fill: '#8888aa', fontSize: 11 }} label={{ value: 'Casualties', fill: '#8888aa', position: 'insideBottom', offset: -5 }} />
                <YAxis dataKey="economic_loss" name="Economic Loss ($M)" tick={{ fill: '#8888aa', fontSize: 11 }} />
                <Tooltip contentStyle={{ background: '#1a1a26', border: '1px solid #2a2a3d', borderRadius: '12px' }} cursor={{ strokeDasharray: '3 3' }} />
                <Scatter data={charts_data.economic_scatter} fill="#ef4444" fillOpacity={0.7} />
              </ScatterChart>
            </ResponsiveContainer>
          </div>
        )}
      </div>
    </div>
  );
}
