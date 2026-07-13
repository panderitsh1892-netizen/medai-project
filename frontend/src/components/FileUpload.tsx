import React, { useState, useRef } from 'react';
import { useAuth } from '../context/AuthContext';
import { UploadCloud, File, AlertCircle, CheckCircle2 } from 'lucide-react';

export default function FileUpload() {
  const { token } = useAuth();
  const fileInputRef = useRef<HTMLInputElement>(null);
  
  const [file, setFile] = useState<File | null>(null);
  const [status, setStatus] = useState<'idle' | 'uploading' | 'success' | 'error'>('idle');
  const [message, setMessage] = useState('');

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
      setStatus('idle');
      setMessage('');
    }
  };

  const handleUpload = async () => {
    if (!file) return;
    
    setStatus('uploading');
    
    // FormData is required to send binary files over HTTP
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch('http://localhost:8000/api/v1/documents/upload', {
        method: 'POST',
        headers: {
          // WE DO NOT SET 'Content-Type' here. 
          // The browser automatically sets it to 'multipart/form-data' with the correct boundary when using FormData.
          'Authorization': `Bearer ${token}`
        },
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || 'Upload failed');
      }

      setStatus('success');
      setMessage('Document uploaded successfully. AI analysis is pending.');
      setFile(null);
      if (fileInputRef.current) fileInputRef.current.value = '';

    } catch (err: any) {
      setStatus('error');
      setMessage(err.message);
    }
  };

  return (
    <div className="bg-white p-6 rounded-xl border border-slate-200 shadow-sm">
      <h3 className="text-lg font-bold mb-4">Upload Medical Record</h3>
      
      <div className="border-2 border-dashed border-slate-300 rounded-lg p-8 text-center bg-slate-50 hover:bg-slate-100 transition">
        <UploadCloud className="mx-auto h-12 w-12 text-slate-400 mb-4" />
        
        <input 
          type="file" 
          ref={fileInputRef}
          onChange={handleFileChange}
          accept=".pdf, image/jpeg, image/png"
          className="hidden" 
        />
        
        <button 
          onClick={() => fileInputRef.current?.click()}
          className="bg-white border border-slate-300 text-slate-700 px-4 py-2 rounded-md font-medium hover:bg-slate-50 transition"
        >
          Select File
        </button>
        <p className="text-xs text-slate-500 mt-2">Supports PDF, JPG, PNG up to 10MB</p>
      </div>

      {file && (
        <div className="mt-4 flex items-center justify-between bg-blue-50 p-3 rounded-md border border-blue-100">
          <div className="flex items-center gap-2">
            <File className="h-5 w-5 text-primary" />
            <span className="text-sm font-medium text-slate-700">{file.name}</span>
          </div>
          <button 
            onClick={handleUpload}
            disabled={status === 'uploading'}
            className="bg-primary text-white px-4 py-1.5 rounded-md text-sm font-medium hover:bg-blue-700 disabled:opacity-50"
          >
            {status === 'uploading' ? 'Uploading...' : 'Upload'}
          </button>
        </div>
      )}

      {status === 'error' && (
        <div className="mt-4 flex items-center gap-2 text-red-600 bg-red-50 p-3 rounded-md text-sm">
          <AlertCircle className="h-4 w-4" /> {message}
        </div>
      )}

      {status === 'success' && (
        <div className="mt-4 flex items-center gap-2 text-green-700 bg-green-50 p-3 rounded-md text-sm">
          <CheckCircle2 className="h-4 w-4" /> {message}
        </div>
      )}
    </div>
  );
}