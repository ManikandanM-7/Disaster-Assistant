import { GraduationCap, Cpu, Database, Globe } from 'lucide-react';

export default function About() {
  const stack = [
    { category: 'Backend', items: ['Python 3.11', 'FastAPI', 'Uvicorn', 'Pydantic v2'], icon: Cpu },
    { category: 'Machine Learning', items: ['Scikit-learn', 'TF-IDF Vectorizer', 'Random Forest', 'Pickle'], icon: Database },
    { category: 'Generative AI', items: ['Google Gemini 2.0 Flash', 'Prompt Engineering', 'JSON Constraint Forcing', 'Fallback Logic'], icon: Globe },
    { category: 'Frontend', items: ['React 18', 'Vite', 'TypeScript', 'Tailwind CSS', 'Recharts'], icon: GraduationCap },
  ];

  return (
    <div className="max-w-4xl mx-auto px-6 py-10">
      <div className="text-center mb-12">
        <h1 className="section-title text-4xl mb-3">About DisasterGuard AI</h1>
        <p className="text-text-secondary max-w-2xl mx-auto">
          An enterprise-grade, full-stack AI application built to demonstrate the integration of traditional ML with modern Generative AI in a production-ready architecture.
        </p>
      </div>

      <div className="card mb-6">
        <h2 className="font-semibold text-lg mb-3">Academic Context</h2>
        <div className="grid md:grid-cols-2 gap-4 text-sm text-text-secondary">
          <div><span className="text-text-muted">Department:</span> Artificial Intelligence & Data Science</div>
          <div><span className="text-text-muted">Course:</span> AGI1401 – AI & Advanced Programming</div>
          <div><span className="text-text-muted">Year / Sem:</span> IV / VII</div>
          <div><span className="text-text-muted">Batch:</span> 2023-2027</div>
          <div><span className="text-text-muted">Institution:</span> M. Kumarasamy College of Engineering</div>
        </div>
      </div>

      <div className="grid md:grid-cols-2 gap-4">
        {stack.map(({ category, items, icon: Icon }) => (
          <div key={category} className="card">
            <div className="flex items-center gap-2 mb-3">
              <Icon className="w-4 h-4 text-accent" />
              <h3 className="font-semibold">{category}</h3>
            </div>
            <div className="flex flex-wrap gap-2">
              {items.map(item => (
                <span key={item} className="text-xs bg-base-surface border border-base-border text-text-secondary px-3 py-1 rounded-lg">{item}</span>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
