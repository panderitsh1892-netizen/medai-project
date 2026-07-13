import { ArrowRight, FileText, Search, Shield } from "lucide-react";
import { Link } from "react-router-dom";

export default function Home() {
  return (
    <div className="flex flex-col items-center justify-center space-y-12 py-12 text-center">
      
      {/* Hero Section */}
      <div className="max-w-3xl space-y-4">
        <h1 className="text-4xl md:text-6xl font-extrabold tracking-tight text-slate-900">
          Intelligent Medical <span className="text-primary">Research Assistant</span>
        </h1>
        <p className="text-lg text-slate-600 md:text-xl leading-relaxed">
          Upload clinical guidelines, research papers, and patient reports. Chat with your documents securely using our multi-agent AI architecture.
        </p>
        <div className="pt-4 flex justify-center">
          <Link to="/login" className="flex items-center gap-2 bg-primary text-white px-6 py-3 rounded-lg font-semibold hover:bg-blue-700 transition">
            Access Dashboard <ArrowRight className="h-5 w-5" />
          </Link>
        </div>
      </div>

      {/* Feature Grid */}
      <div className="grid md:grid-cols-3 gap-8 pt-12 max-w-5xl">
        <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-100 flex flex-col items-center">
          <div className="p-3 bg-blue-50 text-primary rounded-full mb-4"><FileText /></div>
          <h3 className="font-semibold text-lg mb-2">Document RAG</h3>
          <p className="text-slate-500 text-sm">Instantly query hundreds of uploaded medical PDFs with accurate citations.</p>
        </div>
        <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-100 flex flex-col items-center">
          <div className="p-3 bg-green-50 text-secondary rounded-full mb-4"><Search /></div>
          <h3 className="font-semibold text-lg mb-2">Agentic Reasoning</h3>
          <p className="text-slate-500 text-sm">LangGraph orchestrates multiple AI agents for drug interactions and diagnostics.</p>
        </div>
        <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-100 flex flex-col items-center">
          <div className="p-3 bg-purple-50 text-purple-600 rounded-full mb-4"><Shield /></div>
          <h3 className="font-semibold text-lg mb-2">Enterprise Security</h3>
          <p className="text-slate-500 text-sm">Role-based access control, JWT authentication, and isolated vector spaces.</p>
        </div>
      </div>
      
    </div>
  );
}