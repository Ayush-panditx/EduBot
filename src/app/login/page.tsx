'use client';
import { useState, Suspense } from 'react';
import { useRouter, useSearchParams } from 'next/navigation';

function LoginContent() {
  const router = useRouter();
  const searchParams = useSearchParams();
  const defaultRole = searchParams.get('role') || 'student';
  
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      const res = await fetch('http://localhost:8000/api/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password })
      });

      if (res.ok) {
        const data = await res.json();
        sessionStorage.setItem('token', data.access_token);
        
        // Decode token to find role
        const base64Url = data.access_token.split('.')[1];
        let base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
        while (base64.length % 4) base64 += '=';
        const payload = JSON.parse(atob(base64));
        
        // Enforce strict portal separation
        if (payload.role !== defaultRole) {
          sessionStorage.removeItem('token');
          setError(`Invalid Portal: This email is registered as a ${payload.role}. Please use the ${payload.role} portal.`);
          setLoading(false);
          return;
        }
        
        router.push(`/${payload.role}`);
      } else {
        const errData = await res.json();
        let msg = 'Login failed';
        if (typeof errData.detail === 'string') msg = errData.detail;
        else if (Array.isArray(errData.detail)) msg = errData.detail[0]?.msg || 'Validation error';
        else if (errData.detail && typeof errData.detail === 'object') msg = JSON.stringify(errData.detail);
        
        setError(msg);
      }
    } catch (err: any) {
      setError(String(err.message || 'Network error'));
    } finally {
      setLoading(false);
    }
  };

  const roleColors = {
    admin: 'from-purple-500 to-purple-700',
    teacher: 'from-emerald-500 to-emerald-700',
    student: 'from-blue-500 to-blue-700'
  };
  const colorClass = roleColors[defaultRole as keyof typeof roleColors] || roleColors.student;

  return (
    <div className="min-h-screen bg-slate-950 flex items-center justify-center p-4">
      <div className="max-w-md w-full bg-slate-900 border border-slate-800 rounded-3xl p-8 shadow-2xl relative overflow-hidden">
        
        {/* Glow effect */}
        <div className={`absolute top-0 left-1/2 -translate-x-1/2 w-full h-1 bg-gradient-to-r ${colorClass}`} />
        
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-white mb-2 tracking-tight">Welcome Back</h1>
          <p className="text-slate-400">Sign in to your {defaultRole} account</p>
        </div>

        <form onSubmit={handleLogin} className="space-y-6">
          {error && (
            <div className="p-3 bg-red-500/10 border border-red-500/20 rounded-xl text-red-400 text-sm text-center">
              {error}
            </div>
          )}
          
          <div className="space-y-2">
            <label className="text-sm font-medium text-slate-300">Email Address</label>
            <input 
              type="email" 
              required 
              value={email}
              onChange={e => setEmail(e.target.value)}
              className="w-full bg-slate-950 border border-slate-800 rounded-xl px-4 py-3 text-slate-200 placeholder-slate-600 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all"
              placeholder="you@edubot.com"
            />
          </div>
          
          <div className="space-y-2">
            <label className="text-sm font-medium text-slate-300">Password</label>
            <input 
              type="password" 
              required 
              value={password}
              onChange={e => setPassword(e.target.value)}
              className="w-full bg-slate-950 border border-slate-800 rounded-xl px-4 py-3 text-slate-200 placeholder-slate-600 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all"
              placeholder="••••••••"
            />
          </div>

          <button 
            type="submit" 
            disabled={loading}
            className={`w-full py-3.5 rounded-xl text-white font-bold tracking-wide transition-all shadow-lg hover:shadow-xl bg-gradient-to-r ${colorClass} hover:opacity-90 disabled:opacity-50`}
          >
            {loading ? 'Authenticating...' : 'Sign In'}
          </button>
        </form>
      </div>
    </div>
  );
}

export default function Login() {
  return (
    <Suspense fallback={<div className="min-h-screen bg-slate-950 flex items-center justify-center text-white">Loading...</div>}>
      <LoginContent />
    </Suspense>
  );
}

