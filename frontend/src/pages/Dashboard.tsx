import { useAuth } from "../context/AuthContext";
import FileUpload from "../components/FileUpload";

export default function Dashboard() {
  const { token } = useAuth();

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-slate-900">Clinical Dashboard</h1>
      
      <div className="grid md:grid-cols-3 gap-6">
        {/* Left Column: Upload */}
        <div className="md:col-span-1">
          <FileUpload />
        </div>
        
        {/* Right Column: Placeholder for future document list / AI chat */}
        <div className="md:col-span-2 bg-white p-6 rounded-xl shadow-sm border border-slate-200">
          <h3 className="text-lg font-bold mb-4">Your Documents</h3>
          <p className="text-slate-500 text-sm">
            Documents you upload will appear here after AI processing. 
          </p>
        </div>
      </div>
    </div>
  );
}