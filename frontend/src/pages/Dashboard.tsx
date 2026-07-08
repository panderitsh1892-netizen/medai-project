import { useAuth } from "../context/AuthContext";

export default function Dashboard() {
  const { token } = useAuth();

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-slate-900">Clinical Dashboard</h1>
      <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
        <p className="text-slate-600 mb-4">
          Welcome to your secure workspace. This page is protected and only visible to authenticated users.
        </p>
        <div className="p-4 bg-slate-50 border border-slate-200 rounded-md break-all">
          <p className="text-sm font-semibold text-slate-700 mb-2">Your active JWT Token:</p>
          <code className="text-xs text-primary">{token}</code>
        </div>
      </div>
    </div>
  );
}