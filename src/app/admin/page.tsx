'use client';
import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';

export default function AdminDashboard() {
  const router = useRouter();
  const [activeTab, setActiveTab] = useState('knowledge');
  const [tabHistory, setTabHistory] = useState<string[]>(['knowledge']);
  const [isBackNav, setIsBackNav] = useState(false);
  const [isAuthorized, setIsAuthorized] = useState(false);
  const [adminName, setAdminName] = useState('Admin');
  const [adminInitials, setAdminInitials] = useState('AD');

  useEffect(() => {
    if (isBackNav) {
      setIsBackNav(false);
    } else {
      setTabHistory(prev => {
        if (prev[prev.length - 1] === activeTab) return prev;
        return [...prev, activeTab];
      });
    }
  }, [activeTab]);

  const handleBack = () => {
    if (tabHistory.length > 1) {
      setIsBackNav(true);
      const newHistory = [...tabHistory];
      newHistory.pop();
      const prevTab = newHistory[newHistory.length - 1];
      setTabHistory(newHistory);
      setActiveTab(prevTab);
    }
  };

  // Stats
  const [stats, setStats] = useState({ total_documents: 0, active_students: 0, system_status: 'Loading...' });

  // Users
  const [users, setUsers] = useState<any[]>([]);
  const [newUser, setNewUser] = useState({ name: '', email: '', password: '', role: 'student', classLevel: '6', subject: 'Science' });
  const [editingUserId, setEditingUserId] = useState<string | null>(null);

  // Upload
  const [title, setTitle] = useState('');
  const [subject, setSubject] = useState('Science');
  const [classLevel, setClassLevel] = useState('6');
  const [file, setFile] = useState<File | null>(null);
  const [message, setMessage] = useState('');

  // Materials
  const [materials, setMaterials] = useState<any[]>([]);
  const [isRefreshing, setIsRefreshing] = useState(false);
  const [refreshNotice, setRefreshNotice] = useState('');

  const SUBJECTS = ["Hindi", "English", "Mathematics", "Science", "Social Science", "Sanskrit"];
  const CLASSES = ["6", "7", "8", "9", "10", "11", "12"];

  useEffect(() => {
    const token = sessionStorage.getItem('token');
    if (!token || !isAuthorized) return;
    if (activeTab === 'pdfs') {
      fetchMaterials(token);
      fetchStats(token);
    } else if (activeTab === 'users') {
      fetchUsers(token);
      fetchStats(token);
    } else if (activeTab === 'knowledge') {
      fetchStats(token);
    }
  }, [activeTab, isAuthorized]);

  useEffect(() => {
    const token = sessionStorage.getItem('token');
    if (!token || !isAuthorized) return;
    const interval = setInterval(() => {
      fetchStats(token);
      if (activeTab === 'users') fetchUsers(token);
      if (activeTab === 'pdfs') fetchMaterials(token);
    }, 5000);
    return () => clearInterval(interval);
  }, [isAuthorized, activeTab]);

  const fetchStats = async (token: string) => {
    try {
      const res = await fetch('http://localhost:8000/api/admin/stats', { headers: { 'Authorization': `Bearer ${token}` } });
      if (res.ok) setStats(await res.json());
    } catch (e) {}
  };

  const fetchUsers = async (token: string) => {
    try {
      const res = await fetch('http://localhost:8000/api/admin/users', { headers: { 'Authorization': `Bearer ${token}` } });
      if (res.ok) setUsers(await res.json());
    } catch (e) {}
  };

  const fetchMaterials = async (token: string, sync: boolean = false) => {
    try {
      const url = sync ? 'http://localhost:8000/api/materials/?sync=true' : 'http://localhost:8000/api/materials/';
      const res = await fetch(url, { headers: { 'Authorization': `Bearer ${token}` } });
      if (res.ok) setMaterials(await res.json());
    } catch (e) {}
  };

  const handleRefreshMaterials = async () => {
    const token = sessionStorage.getItem('token');
    if (!token) return;
    setIsRefreshing(true);
    try {
      await fetchMaterials(token, true);
      await fetchStats(token);
      setRefreshNotice('Refreshed!');
      setTimeout(() => setRefreshNotice(''), 2000);
    } catch (e) {
      console.error('Refresh failed:', e);
    } finally {
      setTimeout(() => setIsRefreshing(false), 400);
    }
  };

  useEffect(() => {
    const token = sessionStorage.getItem('token');
    if (!token) {
      router.push('/');
      return;
    }
    try {
      const base64Url = token.split('.')[1];
      let base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
      while (base64.length % 4) base64 += '=';
      const payload = JSON.parse(atob(base64));
      if (payload.role !== 'admin') {
        router.push('/');
      } else {
        setIsAuthorized(true);
        const name = payload.name || 'Admin';
        setAdminName(name);
        setAdminInitials(name.substring(0, 2).toUpperCase());
        fetchStats(token);
        fetchUsers(token);
        fetchMaterials(token);
      }
    } catch (e) {
      router.push('/');
    }
  }, [router]);

  const handleUpload = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) return;

    const token = sessionStorage.getItem('token');
    const formData = new FormData();
    formData.append('title', title);
    formData.append('subject', subject);
    formData.append('classLevel', classLevel);
    formData.append('file', file);

    setMessage('Uploading and vectorizing... Please wait.');

    try {
      const res = await fetch('http://localhost:8000/api/materials/upload', {
        method: 'POST',
        headers: { 'Authorization': `Bearer ${token}` },
        body: formData,
      });
      const data = await res.json();
      if (res.ok) {
        setMessage('Success: ' + data.message);
        setTitle(''); setFile(null);
        if (token) {
          fetchStats(token);
          fetchMaterials(token);
        }
        // Auto-switch to Manage PDFs tab after short delay so the admin sees the new entry
        setTimeout(() => {
          setActiveTab('pdfs');
        }, 800);
      } else {
        setMessage('Error: ' + data.detail);
      }
    } catch (err: any) {
      setMessage('Error connecting to server');
    }
  };

  const handleDeleteMaterial = async (id: string) => {
    if(!confirm('Are you sure you want to delete this PDF? It will be removed from the Vector Database.')) return;
    const token = sessionStorage.getItem('token');
    await fetch(`http://localhost:8000/api/materials/${id}`, {
      method: 'DELETE',
      headers: { 'Authorization': `Bearer ${token}` }
    });
    fetchMaterials(token!);
    fetchStats(token!);
  };

  const handleCreateOrUpdateUser = async (e: React.FormEvent) => {
    e.preventDefault();
    const token = sessionStorage.getItem('token');
    try {
      if (editingUserId) {
        await fetch(`http://localhost:8000/api/admin/users/${editingUserId}`, {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${token}` },
          body: JSON.stringify(newUser)
        });
      } else {
        await fetch('http://localhost:8000/api/admin/users', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${token}` },
          body: JSON.stringify(newUser)
        });
      }
      setEditingUserId(null);
      setNewUser({ name: '', email: '', password: '', role: 'student', classLevel: '6', subject: 'Science' });
      fetchUsers(token!);
      fetchStats(token!);
    } catch (e) {
      console.error(e);
    }
  };

  const handleDeleteUser = async (id: string) => {
    if(!confirm('Are you sure you want to delete this user?')) return;
    const token = sessionStorage.getItem('token');
    await fetch(`http://localhost:8000/api/admin/users/${id}`, {
      method: 'DELETE',
      headers: { 'Authorization': `Bearer ${token}` }
    });
    fetchUsers(token!);
    fetchStats(token!);
  };

  const editUser = (u: any) => {
    setEditingUserId(u.id);
    setNewUser({ name: u.name||'', email: u.email||'', password: '', role: u.role||'student', classLevel: u.classLevel||'6', subject: u.subject||'Science' });
    setActiveTab('users');
    window.scrollTo({ top: 0, behavior: 'smooth' }); // Scroll so they see the form
  };

  if (!isAuthorized) return null;

  return (
    <div className="flex h-screen bg-slate-50 font-sans">
      <aside className="w-64 bg-slate-900 text-slate-300 flex flex-col">
        <div className="h-16 flex items-center px-6 border-b border-slate-800">
          <span className="text-xl font-bold text-white tracking-tight">EduBOT <span className="text-purple-500">Admin</span></span>
        </div>
        <nav className="flex-1 py-6 px-4 space-y-2">
          <button onClick={() => setActiveTab('knowledge')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab==='knowledge'?'bg-purple-600/10 text-purple-400':'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 002-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path></svg>
            Upload Syllabus
          </button>
          <button onClick={() => setActiveTab('pdfs')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab==='pdfs'?'bg-purple-600/10 text-purple-400':'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
            Manage PDFs
          </button>
          <button onClick={() => setActiveTab('users')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab==='users'?'bg-purple-600/10 text-purple-400':'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z"></path></svg>
            User Management
          </button>
          <button onClick={() => setActiveTab('settings')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab==='settings'?'bg-purple-600/10 text-purple-400':'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"></path><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path></svg>
            System Settings
          </button>
        </nav>
        <div className="p-4 border-t border-slate-800">
          <button onClick={() => { sessionStorage.removeItem('token'); router.push('/'); }} className="w-full flex items-center justify-center px-4 py-2 bg-slate-800 hover:bg-slate-700 text-sm rounded-lg transition-colors">
            Sign Out
          </button>
        </div>
      </aside>

      <main className="flex-1 flex flex-col overflow-hidden">
        <header className="h-16 bg-white border-b border-gray-200 flex items-center justify-between px-8">
          <div className="flex items-center gap-4">
            <button 
              onClick={handleBack} 
              disabled={tabHistory.length <= 1}
              className="w-8 h-8 flex items-center justify-center rounded-full bg-gray-100 hover:bg-gray-200 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
              title="Go Back"
            >
              <svg className="w-5 h-5 text-gray-700" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M15 19l-7-7 7-7"></path></svg>
            </button>
            <h1 className="text-2xl font-bold text-gray-800">
              {activeTab === 'knowledge' && 'Upload Syllabus Material'}
              {activeTab === 'pdfs' && 'Manage PDFs'}
              {activeTab === 'users' && 'User Management'}
              {activeTab === 'settings' && 'System Settings'}
            </h1>
          </div>
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-full bg-purple-100 flex items-center justify-center text-purple-700 font-bold">{adminInitials}</div>
            <span className="text-sm font-medium text-gray-700">{adminName} (Admin)</span>
          </div>
        </header>

        <div className="flex-1 overflow-y-auto p-8">
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 flex flex-col">
              <span className="text-sm text-gray-500 font-medium">Total Documents Indexed</span>
              <span className="text-3xl font-bold text-gray-900 mt-2">{stats.total_documents}</span>
            </div>
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 flex flex-col">
              <span className="text-sm text-gray-500 font-medium">Active Students</span>
              <span className="text-3xl font-bold text-gray-900 mt-2">{stats.active_students}</span>
            </div>
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 flex flex-col">
              <span className="text-sm text-gray-500 font-medium">System Status</span>
              <span className="text-3xl font-bold text-emerald-500 mt-2 flex items-center"><span className="w-3 h-3 bg-emerald-500 rounded-full mr-2 animate-pulse"></span> {stats.system_status}</span>
            </div>
          </div>

          {activeTab === 'knowledge' && (
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
              <div className="lg:col-span-2 bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden h-fit">
                <div className="p-8 border-b border-gray-100 bg-gray-50/50">
                  <h2 className="text-xl font-bold text-gray-900">Upload Syllabus Material</h2>
                  <p className="text-gray-500 text-sm mt-1">Upload PDF documents to train EduBOT's Vector Database for specific classes.</p>
                </div>
                <div className="p-8">
                  <form onSubmit={handleUpload} className="space-y-6">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                      <div className="space-y-2">
                        <label className="text-sm font-semibold text-gray-700">Document Title</label>
                        <input type="text" placeholder="e.g. Chapter 1: The Cell" required value={title} onChange={e => setTitle(e.target.value)} className="w-full px-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:ring-2 focus:ring-purple-500 outline-none" />
                      </div>
                      <div className="space-y-2">
                        <label className="text-sm font-semibold text-gray-700">Subject</label>
                        <select required value={subject} onChange={e => setSubject(e.target.value)} className="w-full px-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:ring-2 focus:ring-purple-500 outline-none">
                          {SUBJECTS.map(s => <option key={s} value={s}>{s}</option>)}
                        </select>
                      </div>
                    </div>
                    <div className="space-y-2">
                      <label className="text-sm font-semibold text-gray-700">Target Class Level</label>
                      <select required value={classLevel} onChange={e => setClassLevel(e.target.value)} className="w-full px-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:ring-2 focus:ring-purple-500 outline-none">
                        {CLASSES.map(c => <option key={c} value={c}>Class {c}</option>)}
                      </select>
                    </div>
                    <div className="space-y-2">
                      <label className="text-sm font-semibold text-gray-700">PDF File</label>
                      <div className="border-2 border-dashed border-gray-300 rounded-2xl p-8 text-center hover:bg-gray-50 transition-colors">
                        <input type="file" accept=".pdf" required onChange={e => setFile(e.target.files?.[0] || null)} className="w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-purple-50 file:text-purple-700 hover:file:bg-purple-100" />
                      </div>
                    </div>
                    <button type="submit" className="w-full py-4 bg-purple-600 hover:bg-purple-700 text-white font-bold rounded-xl shadow-md">Process & Vectorize Document</button>
                  </form>
                  {message && <div className={`mt-6 p-4 rounded-xl text-sm font-medium ${message.includes('Error') ? 'bg-red-50 text-red-600 border border-red-100' : 'bg-emerald-50 text-emerald-700 border border-emerald-100'}`}>{message}</div>}
                </div>
              </div>
              <div className="space-y-6">
                <div className="bg-gradient-to-br from-purple-600 to-blue-600 rounded-3xl p-8 text-white shadow-lg">
                  <h3 className="font-bold text-xl mb-2">How it works</h3>
                  <p className="text-purple-100 text-sm leading-relaxed mb-6">When you upload a PDF, the backend slices it into logical chunks, converts those chunks into mathematical vectors using Gemini AI, and stores them in ChromaDB. When a student asks a question, EduBOT searches this exact database!</p>
                  <div className="h-1 w-12 bg-white/30 rounded-full"></div>
                </div>
              </div>
            </div>
          )}

          {activeTab === 'pdfs' && (
            <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
              <div className="p-6 border-b border-gray-100 bg-gray-50/50 flex justify-between items-center">
                <div className="flex items-center gap-3">
                  <h2 className="text-lg font-bold text-gray-900">Manage PDFs (Vector DB)</h2>
                  <span className="text-xs bg-purple-100 text-purple-700 font-bold px-2.5 py-1 rounded-full">
                    {materials.length} {materials.length === 1 ? 'file' : 'files'}
                  </span>
                </div>
                <div className="flex items-center gap-2">
                  <button 
                    onClick={handleRefreshMaterials}
                    disabled={isRefreshing}
                    className="px-3.5 py-2 bg-white border border-gray-200 hover:bg-gray-50 text-gray-700 font-bold rounded-lg text-sm transition-all flex items-center gap-2 shadow-sm disabled:opacity-60 cursor-pointer"
                    title="Refresh and sync PDFs"
                  >
                    <svg 
                      className={`w-4 h-4 text-gray-500 transition-transform ${isRefreshing ? 'animate-spin text-purple-600' : ''}`} 
                      fill="none" 
                      stroke="currentColor" 
                      viewBox="0 0 24 24"
                    >
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path>
                    </svg>
                    {isRefreshing ? 'Refreshing...' : refreshNotice ? '✓ Refreshed!' : 'Refresh'}
                  </button>
                  <button onClick={() => setActiveTab('knowledge')} className="px-4 py-2 bg-purple-100 hover:bg-purple-200 text-purple-700 font-bold rounded-lg text-sm transition-colors">Upload New PDF</button>
                </div>
              </div>
              <div className="overflow-x-auto">
                <table className="w-full text-left border-collapse">
                   <thead>
                     <tr className="bg-gray-50 border-b border-gray-100 text-gray-500 text-sm">
                       <th className="px-6 py-4 font-semibold">Title</th>
                       <th className="px-6 py-4 font-semibold">Subject</th>
                       <th className="px-6 py-4 font-semibold">Class Level</th>
                       <th className="px-6 py-4 font-semibold">Filename</th>
                       <th className="px-6 py-4 font-semibold">Chunks</th>
                       <th className="px-6 py-4 font-semibold">Status</th>
                       <th className="px-6 py-4 font-semibold text-right">Actions</th>
                     </tr>
                   </thead>
                  <tbody className="divide-y divide-gray-100 text-sm">
                    {materials.map(m => (
                      <tr key={m.id} className="hover:bg-gray-50/50">
                        <td className="px-6 py-4 font-medium text-gray-900">{m.title}</td>
                        <td className="px-6 py-4 text-gray-600">{m.subject}</td>
                        <td className="px-6 py-4 text-gray-600">Class {m.classLevel}</td>
                        <td className="px-6 py-4 text-gray-500 text-xs font-mono">{m.filename}</td>
                        <td className="px-6 py-4 text-gray-700 font-bold">{m.chunks_count || 0}</td>
                        <td className="px-6 py-4">
                          {m.status === 'success' ? (
                            <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-100 text-emerald-700">✓ Success</span>
                          ) : m.status === 'uploading' ? (
                            <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-blue-100 text-blue-700 animate-pulse">⟳ Uploading...</span>
                          ) : m.status === 'failed' ? (
                            <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-red-100 text-red-700">✗ Failed</span>
                          ) : (
                            <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-100 text-emerald-700">✓ Success</span>
                          )}
                        </td>
                        <td className="px-6 py-4 text-right">
                          <button onClick={() => handleDeleteMaterial(m.id)} className="text-red-600 hover:text-red-800 font-medium bg-red-50 hover:bg-red-100 px-3 py-1 rounded-md transition-colors">Delete</button>
                        </td>
                      </tr>
                    ))}
                    {materials.length === 0 && (
                      <tr><td colSpan={7} className="text-center p-8 text-gray-500">No materials indexed yet. Upload a PDF to get started.</td></tr>
                    )}
                  </tbody>
                </table>
              </div>
            </div>
          )}

          {activeTab === 'users' && (
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
              
              <div className="lg:col-span-1 bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden h-fit">
                <div className="p-6 border-b border-gray-100 bg-gray-50/50">
                  <h2 className="text-lg font-bold text-gray-900">{editingUserId ? 'Edit User' : 'Create New User'}</h2>
                </div>
                <div className="p-6">
                  <form onSubmit={handleCreateOrUpdateUser} className="space-y-4">
                    <div className="space-y-1">
                      <label className="text-sm font-semibold text-gray-700">Role</label>
                      <select value={newUser.role} onChange={e => setNewUser({...newUser, role: e.target.value})} className="w-full px-3 py-2 bg-gray-50 border border-gray-200 rounded-lg outline-none">
                        <option value="student">Student</option>
                        <option value="teacher">Teacher</option>
                      </select>
                    </div>
                    <div className="space-y-1">
                      <label className="text-sm font-semibold text-gray-700">Full Name</label>
                      <input type="text" required value={newUser.name} onChange={e => setNewUser({...newUser, name: e.target.value})} className="w-full px-3 py-2 bg-gray-50 border border-gray-200 rounded-lg outline-none" />
                    </div>
                    <div className="space-y-1">
                      <label className="text-sm font-semibold text-gray-700">Email Address</label>
                      <input type="email" required value={newUser.email} onChange={e => setNewUser({...newUser, email: e.target.value})} className="w-full px-3 py-2 bg-gray-50 border border-gray-200 rounded-lg outline-none" />
                    </div>
                    <div className="space-y-1">
                      <label className="text-sm font-semibold text-gray-700">Password {editingUserId && '(Leave blank to keep current)'}</label>
                      <input type="password" required={!editingUserId} value={newUser.password} onChange={e => setNewUser({...newUser, password: e.target.value})} className="w-full px-3 py-2 bg-gray-50 border border-gray-200 rounded-lg outline-none" />
                    </div>
                    
                    {newUser.role === 'student' && (
                      <div className="space-y-1">
                        <label className="text-sm font-semibold text-gray-700">Class Level</label>
                        <select required value={newUser.classLevel} onChange={e => setNewUser({...newUser, classLevel: e.target.value})} className="w-full px-3 py-2 bg-gray-50 border border-gray-200 rounded-lg outline-none">
                          {CLASSES.map(c => <option key={c} value={c}>Class {c}</option>)}
                        </select>
                      </div>
                    )}

                    {newUser.role === 'teacher' && (
                      <div className="space-y-1">
                        <label className="text-sm font-semibold text-gray-700">Subject Specialty</label>
                        <select required value={newUser.subject} onChange={e => setNewUser({...newUser, subject: e.target.value})} className="w-full px-3 py-2 bg-gray-50 border border-gray-200 rounded-lg outline-none">
                          {SUBJECTS.map(s => <option key={s} value={s}>{s}</option>)}
                        </select>
                      </div>
                    )}

                    <div className="pt-2 flex gap-2">
                      <button type="submit" className="flex-1 py-2 bg-purple-600 hover:bg-purple-700 text-white font-bold rounded-lg">{editingUserId ? 'Update' : 'Create'}</button>
                      {editingUserId && <button type="button" onClick={() => {setEditingUserId(null); setNewUser({name:'',email:'',password:'',role:'student',classLevel:'6',subject:'Science'});}} className="flex-1 py-2 bg-gray-200 hover:bg-gray-300 text-gray-800 font-bold rounded-lg">Cancel</button>}
                    </div>
                  </form>
                </div>
              </div>

              <div className="lg:col-span-2 bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden h-fit">
                <div className="p-6 border-b border-gray-100 bg-gray-50/50">
                  <h2 className="text-lg font-bold text-gray-900">Manage Users</h2>
                </div>
                <div className="overflow-x-auto">
                  <table className="w-full text-left border-collapse">
                    <thead>
                      <tr className="bg-gray-50 border-b border-gray-100 text-gray-500 text-sm">
                        <th className="px-6 py-4 font-semibold">Name</th>
                        <th className="px-6 py-4 font-semibold">Email</th>
                        <th className="px-6 py-4 font-semibold">Role & Info</th>
                        <th className="px-6 py-4 font-semibold text-right">Actions</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-100 text-sm">
                      {users.map(u => (
                        <tr key={u.id} className="hover:bg-gray-50/50">
                          <td className="px-6 py-4 font-medium text-gray-900">{u.name || '-'}</td>
                          <td className="px-6 py-4 text-gray-600">{u.email}</td>
                          <td className="px-6 py-4">
                            <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${u.role === 'student' ? 'bg-blue-100 text-blue-800' : 'bg-emerald-100 text-emerald-800'}`}>
                              {u.role.toUpperCase()} 
                              {u.role === 'student' && u.classLevel ? ` - Class ${u.classLevel}` : ''} 
                              {u.role === 'teacher' && u.subject ? ` - ${u.subject}` : ''}
                            </span>
                          </td>
                          <td className="px-6 py-4 text-right space-x-3">
                            <button onClick={() => editUser(u)} className="text-blue-600 hover:text-blue-800 font-medium">Edit</button>
                            <button onClick={() => handleDeleteUser(u.id)} className="text-red-600 hover:text-red-800 font-medium">Delete</button>
                          </td>
                        </tr>
                      ))}
                      {users.length === 0 && (
                        <tr><td colSpan={4} className="text-center p-8 text-gray-500">No users found</td></tr>
                      )}
                    </tbody>
                  </table>
                </div>
              </div>

            </div>
          )}
          
          {activeTab === 'settings' && (
            <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden p-8">
              <h2 className="text-xl font-bold text-gray-900 mb-4">System Settings</h2>
              <p className="text-gray-600">Settings are currently managed via the backend configuration files.</p>
            </div>
          )}

        </div>
      </main>
    </div>
  );
}

