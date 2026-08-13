import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Loader2, AlertTriangle, MapPin, Zap, Brain, BarChart3 } from 'lucide-react';
import { classifyEmergency, type ClassifyResponse } from '../lib/api';

const EXAMPLES = [
  'A 6.5 magnitude earthquake struck the coastal region causing building collapses and fires',
  'Severe flooding due to heavy monsoon rains has submerged entire residential areas',
  'A wildfire is spreading rapidly through dry forest areas threatening nearby settlements',
  'Category 4 cyclone approaching eastern coastline with 200 km/h sustained winds',
];

const DISASTER_EMOJIS: Record<string, string> = {
  Earthquake: '🏚️', Flood: '🌊', Cyclone: '🌀', Fire: '🔥',
  Landslide: '⛰️', Tsunami: '🌊', Drought: '☀️', 'Industrial Accident': '🏭'
};

const SEVERITY_COLORS = [
  '', 'bg-severity-1/20 text-severity-1 border-severity-1/30',
  'bg-severity-2/20 text-severity-2 border-severity-2/30',
  'bg-severity-3/20 text-severity-3 border-severity-3/30',
  'bg-severity-4/20 text-severity-4 border-severity-4/30',
  'bg-severity-5/20 text-severity-5 border-severity-5/30',
];

export default function Home() {
  const [description, setDescription] = useState('');
  const [location, setLocation] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<ClassifyResponse | null>(null);
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (description.trim().length < 10) {
      setError('Please provide at least 10 characters.');
      return;
    }
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const res = await classifyEmergency(description, location);
      setResult(res);
    } catch (err) {
      setError('Failed to connect to the server. Please make sure the backend is running.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen">
      {/* Hero */}
      <section className="max-w-4xl mx-auto px-6 pt-20 pb-12 text-center">
        <div className="inline-flex items-center gap-2 border border-accent/30 bg-accent-glow text-accent text-sm font-medium px-4 py-1.5 rounded-full mb-6">
          <Zap className="w-3.5 h-3.5" />
          AI-Powered Emergency Analysis
        </div>
        <h1 className="text-5xl md:text-6xl font-display font-bold leading-tight mb-4">
          Intelligent Disaster
          <span className="text-accent"> Information</span> Assistant
        </h1>
        <p className="text-text-secondary text-lg max-w-2xl mx-auto">
          Classify any emergency situation instantly using Machine Learning and get context-aware safety protocols powered by Google Gemini AI.
        </p>
      </section>

      {/* Classification Form */}
      <section className="max-w-3xl mx-auto px-6 pb-16">
        <form onSubmit={handleSubmit} className="card space-y-4">
          <div>
            <label className="text-text-secondary text-sm font-medium mb-2 block">Emergency Description *</label>
            <textarea
              id="disaster-description"
              value={description}
              onChange={e => setDescription(e.target.value)}
              rows={5}
              placeholder="Describe the emergency situation in detail..."
              className="input-field resize-none"
              required
            />
          </div>

          {/* Example chips */}
          <div className="flex flex-wrap gap-2">
            {EXAMPLES.map((ex, i) => (
              <button
                key={i}
                type="button"
                onClick={() => setDescription(ex)}
                className="text-xs bg-base-surface border border-base-border text-text-muted hover:text-text-secondary hover:border-accent/40 px-3 py-1.5 rounded-lg transition-all truncate max-w-[240px]"
              >
                {ex.substring(0, 45)}...
              </button>
            ))}
          </div>

          <div>
            <label className="text-text-secondary text-sm font-medium mb-2 block flex items-center gap-1.5"><MapPin className="w-3.5 h-3.5" /> Location (optional)</label>
            <input
              type="text"
              value={location}
              onChange={e => setLocation(e.target.value)}
              placeholder="e.g. Chennai, India"
              className="input-field"
            />
          </div>

          {error && (
            <div className="flex items-center gap-2 text-accent text-sm bg-accent-glow border border-accent/20 rounded-xl px-4 py-3">
              <AlertTriangle className="w-4 h-4 shrink-0" />
              {error}
            </div>
          )}

          <button type="submit" disabled={loading} className="btn-primary w-full flex items-center justify-center gap-2">
            {loading ? (<><Loader2 className="w-4 h-4 animate-spin" /> Analyzing...</>) : 'Analyze Emergency'}
          </button>
        </form>

        {/* Result */}
        {result && <ResultPanel result={result} />}
      </section>

      {/* Features */}
      {!result && (
        <section className="max-w-5xl mx-auto px-6 pb-20 grid md:grid-cols-3 gap-4">
          {[
            { icon: Brain, title: 'Smart Classification', desc: 'TF-IDF + Random Forest NLP pipeline identifies disaster type with confidence scoring.' },
            { icon: Zap, title: 'Gemini AI Insights', desc: 'Google Gemini 2.0 generates structured, context-aware safety protocols in real-time.' },
            { icon: BarChart3, title: 'Data Analytics', desc: 'Interactive Recharts dashboards powered by a live FastAPI analytics endpoint.' },
          ].map(({ icon: Icon, title, desc }) => (
            <div key={title} className="card hover:border-accent/30 transition-colors">
              <div className="w-10 h-10 bg-accent-glow rounded-xl flex items-center justify-center mb-4">
                <Icon className="w-5 h-5 text-accent" />
              </div>
              <h3 className="font-semibold text-text-primary mb-1">{title}</h3>
              <p className="text-text-secondary text-sm leading-relaxed">{desc}</p>
            </div>
          ))}
        </section>
      )}
    </div>
  );
}

function ResultPanel({ result }: { result: ClassifyResponse }) {
  const { classification, recommendations, evacuation_plan, gemini_available } = result;
  const emoji = DISASTER_EMOJIS[classification.disaster_type] || '🚨';
  const sevColor = SEVERITY_COLORS[classification.severity] || SEVERITY_COLORS[3];

  return (
    <div className="mt-6 space-y-4 animate-slide-up">
      {/* Classification Card */}
      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <h2 className="section-title">Classification Result</h2>
          {!gemini_available && (
            <span className="text-xs bg-amber-500/10 text-amber-400 border border-amber-500/20 px-3 py-1 rounded-full">Fallback Recommendations</span>
          )}
        </div>
        <div className="flex items-center gap-4 mb-4">
          <span className="text-5xl">{emoji}</span>
          <div>
            <h3 className="text-2xl font-display font-bold">{classification.disaster_type}</h3>
            <div className="flex items-center gap-2 mt-1">
              <span className={`severity-badge border ${sevColor}`}>Severity {classification.severity}/5</span>
              <span className="text-text-muted text-sm">{(classification.confidence * 100).toFixed(1)}% confidence</span>
            </div>
          </div>
        </div>
        {/* Confidence bar */}
        <div className="w-full bg-base-surface rounded-full h-1.5">
          <div className="bg-accent h-1.5 rounded-full transition-all duration-700" style={{ width: `${classification.confidence * 100}%` }} />
        </div>
      </div>

      {/* Recommendations */}
      {recommendations && (
        <div className="card">
          <h2 className="section-title mb-4">AI Safety Recommendations</h2>
          {recommendations.summary && (
            <p className="text-text-secondary text-sm leading-relaxed bg-base-surface rounded-xl p-4 mb-4">{recommendations.summary}</p>
          )}
          {recommendations.immediate_actions?.length > 0 && (
            <div className="mb-4">
              <h4 className="text-sm font-semibold text-text-secondary uppercase tracking-wider mb-2">⚠️ Immediate Actions</h4>
              <ul className="space-y-1.5">
                {recommendations.immediate_actions.map((a, i) => <li key={i} className="flex gap-2 text-sm"><span className="text-accent mt-0.5">→</span>{a}</li>)}
              </ul>
            </div>
          )}
          <div className="grid md:grid-cols-2 gap-4 mb-4">
            {recommendations.do_list?.length > 0 && (
              <div>
                <h4 className="text-sm font-semibold text-severity-1 uppercase tracking-wider mb-2">✅ Do's</h4>
                <ul className="space-y-1">
                  {recommendations.do_list.map((d, i) => <li key={i} className="text-sm text-text-secondary">• {d}</li>)}
                </ul>
              </div>
            )}
            {recommendations.dont_list?.length > 0 && (
              <div>
                <h4 className="text-sm font-semibold text-severity-4 uppercase tracking-wider mb-2">❌ Don'ts</h4>
                <ul className="space-y-1">
                  {recommendations.dont_list.map((d, i) => <li key={i} className="text-sm text-text-secondary">• {d}</li>)}
                </ul>
              </div>
            )}
          </div>
          {recommendations.emergency_contacts?.length > 0 && (
            <div>
              <h4 className="text-sm font-semibold text-text-secondary uppercase tracking-wider mb-2">📞 Emergency Contacts</h4>
              <div className="flex flex-wrap gap-2">
                {recommendations.emergency_contacts.map((c, i) => <span key={i} className="text-xs bg-base-surface border border-base-border px-3 py-1.5 rounded-lg text-text-secondary">{c}</span>)}
              </div>
            </div>
          )}
          {evacuation_plan && (
            <div className="mt-4 bg-base-surface rounded-xl p-4">
              <h4 className="text-sm font-semibold text-text-secondary uppercase tracking-wider mb-2">🏃 Evacuation Plan</h4>
              <p className="text-sm text-text-secondary leading-relaxed whitespace-pre-line">{evacuation_plan}</p>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
