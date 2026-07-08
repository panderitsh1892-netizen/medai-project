export default function Login() {
  return (
    <div className="max-w-md mx-auto bg-white p-8 border border-slate-200 rounded-xl shadow-sm mt-12">
      <h2 className="text-2xl font-bold text-center mb-6">Welcome Back</h2>
      <p className="text-slate-500 text-center mb-8">Authentication forms will be implemented in the next phase.</p>
      
      {/* Placeholder for the login form */}
      <div className="space-y-4">
        <div className="h-10 bg-slate-100 rounded animate-pulse"></div>
        <div className="h-10 bg-slate-100 rounded animate-pulse"></div>
        <div className="h-10 bg-primary/20 rounded animate-pulse mt-6"></div>
      </div>
    </div>
  );
}