'use client';
import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';

export default function TeacherDashboard() {
  const router = useRouter();
  const [activeTab, setActiveTab] = useState('performance');
  const [tabHistory, setTabHistory] = useState<string[]>(['performance']);
  const [isBackNav, setIsBackNav] = useState(false);
  const [isAuthorized, setIsAuthorized] = useState(false);
  const [teacherName, setTeacherName] = useState('Teacher');
  const [teacherInitials, setTeacherInitials] = useState('T');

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
  
  // Data
  const [students, setStudents] = useState<any[]>([]);
  const [submissions, setSubmissions] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [filterClass, setFilterClass] = useState('All');
  
  // New States
  const [paperSubmissions, setPaperSubmissions] = useState<any[]>([]);
  const [quizzes, setQuizzes] = useState<any[]>([]);
  const [manageQuizClass, setManageQuizClass] = useState('6');
  const [manageQuizSubject, setManageQuizSubject] = useState('Science');
  const [marksInput, setMarksInput] = useState<Record<string, string>>({});

  // Quiz Form
  const [quizTitle, setQuizTitle] = useState('');
  const [quizClass, setQuizClass] = useState('6');
  const [quizSubject, setQuizSubject] = useState('Science');
  const [questions, setQuestions] = useState([{ text: '', options: ['', '', '', ''], correctAnswerIndex: 0 }]);
  const [quizMessage, setQuizMessage] = useState('');
  const [editingQuizId, setEditingQuizId] = useState<string | null>(null);

  // Manage Papers
  const [managePapers, setManagePapers] = useState<any[]>([]);
  const [managePaperClass, setManagePaperClass] = useState('6');
  const [managePaperSubject, setManagePaperSubject] = useState('Science');
  const [editingPaperId, setEditingPaperId] = useState<string | null>(null);
  const [editingPaperTitle, setEditingPaperTitle] = useState('');
  const [editingPaperFile, setEditingPaperFile] = useState<File | null>(null);

  // Additional Feature States
  const [perfFilterClass, setPerfFilterClass] = useState('All');
  const [perfFilterStudent, setPerfFilterStudent] = useState('All');
  
  const [chatHistoryClass, setChatHistoryClass] = useState('All');
  const [chatHistoryStudent, setChatHistoryStudent] = useState('');
  const [chatHistory, setChatHistory] = useState<any[]>([]);

  const [tickets, setTickets] = useState<any[]>([]);
  const [ticketReplyBody, setTicketReplyBody] = useState<Record<string, string>>({});

  // Paper Form
  const [paperTitle, setPaperTitle] = useState('');
  const [paperClass, setPaperClass] = useState('6');
  const [paperSubject, setPaperSubject] = useState('Science');
  const [paperFile, setPaperFile] = useState<File | null>(null);
  const [quizScore, setQuizScore] = useState<{score: number, total: number} | null>(null);
  const [selectedTicketId, setSelectedTicketId] = useState<string | null>(null);
  const [paperMessage, setPaperMessage] = useState('');

  useEffect(() => {
    const token = sessionStorage.getItem('token');
    if (!token) {
      router.push('/login');
      return;
    }
    try {
      const base64Url = token.split('.')[1];
      let base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
      while (base64.length % 4) base64 += '=';
      const payload = JSON.parse(atob(base64));
      if (payload.role !== 'teacher') {
        router.push('/login');
      } else {
        setIsAuthorized(true);
        const name = payload.name || 'Teacher';
        setTeacherName(name);
        setTeacherInitials(name.substring(0, 2).toUpperCase());
        fetchStudents(token);
        fetchSubmissions(token);
      }
    } catch (e) {
      router.push('/login');
    }
  }, [router]);

  useEffect(() => {
    const token = sessionStorage.getItem('token');
    if (!token || !isAuthorized) return;
    const interval = setInterval(() => {
      fetchStudents(token);
      fetchSubmissions(token);
      if (activeTab === 'paper_submissions') fetchPaperSubmissions();
      if (activeTab === 'manage_quizzes') fetchManageQuizzes();
      if (activeTab === 'manage_papers') fetchManagePapers();
      if (activeTab === 'support') fetchTickets();
      if (activeTab === 'history') fetchChatHistory();
    }, 10000);
    return () => clearInterval(interval);
  }, [isAuthorized, activeTab, manageQuizClass, manageQuizSubject, managePaperClass, managePaperSubject, chatHistoryStudent]);

  const fetchStudents = async (token: string) => {
    try {
      const res = await fetch('http://localhost:8000/api/admin/users', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.ok) {
        const data = await res.json();
        setStudents(data.filter((u: any) => u.role === 'student'));
      }
    } catch (err) {}
  };

  const fetchSubmissions = async (token: string) => {
    try {
      const res = await fetch('http://localhost:8000/api/assessments/submissions', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.ok) setSubmissions(await res.json());
    } catch (err) {} finally {
      setLoading(false);
    }
  };

  const fetchPaperSubmissions = async () => {
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch('http://localhost:8000/api/assessments/paper/submissions', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.ok) setPaperSubmissions(await res.json());
    } catch (err) {}
  };

  const fetchManageQuizzes = async () => {
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch(`http://localhost:8000/api/assessments/quiz?classLevel=${manageQuizClass}&subject=${manageQuizSubject}`, {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.ok) setQuizzes(await res.json());
    } catch (err) {}
  };

  const fetchManagePapers = async () => {
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch(`http://localhost:8000/api/assessments/paper?classLevel=${managePaperClass}&subject=${managePaperSubject}`, {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.ok) setManagePapers(await res.json());
    } catch (err) {}
  };

  const fetchTickets = async () => {
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch('http://localhost:8000/api/support/', { headers: { 'Authorization': `Bearer ${token}` } });
      if (res.ok) setTickets(await res.json());
    } catch (err) {}
  };

  const fetchChatHistory = async () => {
    if (!chatHistoryStudent) return;
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch(`http://localhost:8000/api/chat/history?student_id=${chatHistoryStudent}`, { headers: { 'Authorization': `Bearer ${token}` } });
      if (res.ok) setChatHistory(await res.json());
    } catch (err) {}
  };

  useEffect(() => {
    if (activeTab === 'paper_submissions') fetchPaperSubmissions();
    if (activeTab === 'manage_quizzes') fetchManageQuizzes();
    if (activeTab === 'manage_papers') fetchManagePapers();
    if (activeTab === 'support') fetchTickets();
    if (activeTab === 'history') fetchChatHistory();
  }, [activeTab, manageQuizClass, manageQuizSubject, managePaperClass, managePaperSubject, chatHistoryStudent]);

  const addQuestion = () => {
    setQuestions([...questions, { text: '', options: ['', '', '', ''], correctAnswerIndex: 0 }]);
  };

  const handleCreateQuiz = async (e: React.FormEvent) => {
    e.preventDefault();
    setQuizMessage(editingQuizId ? 'Updating quiz...' : 'Creating quiz...');
    const token = sessionStorage.getItem('token');
    try {
      const url = editingQuizId ? `http://localhost:8000/api/assessments/quiz/${editingQuizId}` : 'http://localhost:8000/api/assessments/quiz';
      const method = editingQuizId ? 'PUT' : 'POST';
      const res = await fetch(url, {
        method: method,
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          title: quizTitle,
          classLevel: parseInt(quizClass),
          subject: quizSubject,
          questions: questions
        })
      });
      if (res.ok) {
        setQuizMessage(editingQuizId ? 'Quiz updated successfully!' : 'Quiz created successfully!');
        setQuizTitle('');
        setQuestions([{ text: '', options: ['', '', '', ''], correctAnswerIndex: 0 }]);
        setEditingQuizId(null);
      } else {
        const err = await res.json().catch(() => ({ detail: 'Unknown error' }));
        setQuizMessage(`Failed to save quiz: ${JSON.stringify(err.detail)}`);
      }
    } catch (err: any) {
      setQuizMessage(`Error: ${err.message}`);
    }
  };

  const handleUploadPaper = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!paperFile) return;
    setPaperMessage('Uploading...');
    const token = sessionStorage.getItem('token');
    
    const formData = new FormData();
    formData.append('title', paperTitle);
    formData.append('subject', paperSubject);
    formData.append('classLevel', paperClass);
    formData.append('file', paperFile);

    try {
      const res = await fetch('http://localhost:8000/api/assessments/paper', {
        method: 'POST',
        headers: { 'Authorization': `Bearer ${token}` },
        body: formData
      });
      if (res.ok) {
        setPaperMessage('Question paper uploaded!');
        setPaperTitle('');
        setPaperFile(null);
      } else {
        const err = await res.json().catch(() => ({ detail: 'Unknown error' }));
        setPaperMessage(`Upload failed: ${JSON.stringify(err.detail)}`);
      }
    } catch (err: any) {
      setPaperMessage(`Upload error: ${err.message}`);
    }
  };

  const handleGradeSubmission = async (submissionId: string) => {
    const marks = marksInput[submissionId];
    if (!marks) return;
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch(`http://localhost:8000/api/assessments/paper/submissions/${submissionId}/marks`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${token}` },
        body: JSON.stringify({ marks })
      });
      if (res.ok) {
        fetchPaperSubmissions();
        setMarksInput(prev => { const n = {...prev}; delete n[submissionId]; return n; });
      }
    } catch (err) {}
  };

  const handleDeletePaperSubmission = async (submissionId: string) => {
    if (!confirm('Are you sure you want to delete this submission?')) return;
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch(`http://localhost:8000/api/assessments/paper/submissions/${submissionId}`, {
        method: 'DELETE',
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.ok) {
        fetchPaperSubmissions();
        if (token) fetchSubmissions(token);
      }
    } catch (err) {}
  };

  const handleDeleteQuizSubmission = async (submissionId: string) => {
    if (!confirm('Are you sure you want to delete this quiz performance record?')) return;
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch(`http://localhost:8000/api/assessments/submissions/${submissionId}`, {
        method: 'DELETE',
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.ok && token) fetchSubmissions(token);
    } catch (err) {}
  };

  const handleDeleteQuiz = async (quizId: string) => {
    if (!confirm('Are you sure you want to delete this quiz?')) return;
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch(`http://localhost:8000/api/assessments/quiz/${quizId}`, {
        method: 'DELETE',
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.ok) fetchManageQuizzes();
    } catch (err) {}
  };

  const handleDeletePaper = async (paperId: string) => {
    if (!confirm('Are you sure you want to delete this paper?')) return;
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch(`http://localhost:8000/api/assessments/paper/${paperId}`, {
        method: 'DELETE',
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.ok) fetchManagePapers();
    } catch (err) {}
  };

  const handleUpdatePaper = async (paperId: string) => {
    const token = sessionStorage.getItem('token');
    const formData = new FormData();
    formData.append('title', editingPaperTitle);
    if (editingPaperFile) {
        formData.append('file', editingPaperFile);
    }
    try {
      const res = await fetch(`http://localhost:8000/api/assessments/paper/${paperId}`, {
        method: 'PUT',
        headers: { 'Authorization': `Bearer ${token}` },
        body: formData
      });
      if (res.ok) {
        setEditingPaperId(null);
        setEditingPaperFile(null);
        fetchManagePapers();
      }
    } catch (err) {}
  };

  const handleReplyTicket = async (ticketId: string) => {
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch(`http://localhost:8000/api/support/${ticketId}/reply`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${token}` },
        body: JSON.stringify({ body: ticketReplyBody[ticketId] || '' })
      });
      if (res.ok) {
        setTicketReplyBody(prev => { const n = {...prev}; delete n[ticketId]; return n; });
        fetchTickets();
      }
    } catch(e) {}
  };

  const handleResolveTicket = async (ticketId: string) => {
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch(`http://localhost:8000/api/support/${ticketId}/resolve`, {
        method: 'PUT',
        headers: { 'Authorization': `Bearer ${token}` }
      });
      if (res.ok) fetchTickets();
    } catch(e) {}
  };

  if (!isAuthorized) return null;

  return (
    <div className="flex h-screen bg-slate-50 font-sans">
      
      {/* Sidebar */}
      <aside className="w-64 bg-slate-900 text-slate-300 flex flex-col">
        <div className="h-16 flex items-center px-6 border-b border-slate-800">
          <span className="text-xl font-bold text-white tracking-tight">EduBOT <span className="text-emerald-500">Teacher</span></span>
        </div>
        <nav className="flex-1 py-6 px-4 space-y-2">
          <button onClick={() => setActiveTab('students')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'students' ? 'bg-emerald-600/10 text-emerald-400' : 'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z"></path></svg>
            View Students
          </button>
          <button onClick={() => setActiveTab('performance')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'performance' ? 'bg-emerald-600/10 text-emerald-400' : 'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M16 8v8m-4-5v5m-4-2v2m-2 4h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"></path></svg>
            Student Performance
          </button>
          <button onClick={() => setActiveTab('create_quiz')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'create_quiz' ? 'bg-emerald-600/10 text-emerald-400' : 'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 4v16m8-8H4"></path></svg>
            Create Quiz
          </button>
          <button onClick={() => setActiveTab('upload_paper')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'upload_paper' ? 'bg-emerald-600/10 text-emerald-400' : 'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"></path></svg>
            Upload Question Paper
          </button>
          <button onClick={() => setActiveTab('paper_submissions')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'paper_submissions' ? 'bg-emerald-600/10 text-emerald-400' : 'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
            Paper Submissions
          </button>
          <button onClick={() => setActiveTab('manage_quizzes')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'manage_quizzes' ? 'bg-emerald-600/10 text-emerald-400' : 'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path></svg>
            Manage Quizzes
          </button>
          <button onClick={() => setActiveTab('manage_papers')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'manage_papers' ? 'bg-emerald-600/10 text-emerald-400' : 'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
            Manage Papers
          </button>
          <button onClick={() => setActiveTab('history')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'history' ? 'bg-emerald-600/10 text-emerald-400' : 'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
            Student Chat History
          </button>
          <button onClick={() => setActiveTab('support')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'support' ? 'bg-emerald-600/10 text-emerald-400' : 'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>
            Support Tickets
          </button>
        </nav>
        <div className="p-4 border-t border-slate-800">
          <button onClick={() => { sessionStorage.removeItem('token'); router.push('/'); }} className="w-full flex items-center justify-center px-4 py-2 bg-slate-800 hover:bg-slate-700 text-sm rounded-lg transition-colors">
            Sign Out
          </button>
        </div>
      </aside>

      {/* Main Content */}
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
              {activeTab === 'performance' && 'Student Performance'}
              {activeTab === 'create_quiz' && 'Create Multiple Choice Quiz'}
              {activeTab === 'upload_paper' && 'Upload Question Paper'}
            </h1>
          </div>
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-full bg-emerald-100 flex items-center justify-center text-emerald-700 font-bold">{teacherInitials}</div>
            <span className="text-sm font-medium text-gray-700">{teacherName} (Teacher)</span>
          </div>
        </header>

        <div className="flex-1 overflow-y-auto p-8">
          <div className="max-w-5xl mx-auto">
            {/* Tab: View Students */}
            {activeTab === 'students' && (
              <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
                <div className="p-8 border-b border-gray-100 bg-gray-50/50 flex justify-between items-center">
                  <div>
                    <h2 className="text-xl font-bold text-gray-900">Student Directory</h2>
                    <p className="text-gray-500 text-sm mt-1">View all students registered in the system.</p>
                  </div>
                  <div>
                    <select 
                      value={filterClass} 
                      onChange={e => setFilterClass(e.target.value)}
                      className="px-4 py-2 bg-white border border-gray-200 rounded-lg outline-none focus:ring-2 focus:ring-emerald-500"
                    >
                      <option value="All">All Classes</option>
                      {[6, 7, 8, 9, 10, 11, 12].map(c => <option key={c} value={c.toString()}>Class {c}</option>)}
                    </select>
                  </div>
                </div>
                <div className="p-0">
                  <table className="w-full text-left border-collapse">
                    <thead>
                      <tr className="bg-gray-50 border-b border-gray-100 text-gray-500 text-sm">
                        <th className="px-8 py-4 font-semibold">Name</th>
                        <th className="px-8 py-4 font-semibold">Email</th>
                        <th className="px-8 py-4 font-semibold">Class Level</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-100 text-sm">
                      {loading ? (
                        <tr><td colSpan={3} className="text-center py-8 text-gray-500">Loading...</td></tr>
                      ) : students.filter(s => filterClass === 'All' || s.classLevel === filterClass).length === 0 ? (
                        <tr><td colSpan={3} className="text-center py-8 text-gray-500">No students found for this class.</td></tr>
                      ) : (
                        students.filter(s => filterClass === 'All' || s.classLevel === filterClass).map((student, i) => (
                          <tr key={i} className="hover:bg-gray-50/50 transition-colors">
                            <td className="px-8 py-4 font-medium text-gray-900">{student.name || 'N/A'}</td>
                            <td className="px-8 py-4 text-gray-600">{student.email}</td>
                            <td className="px-8 py-4">
                              <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                                Class {student.classLevel}
                              </span>
                            </td>
                          </tr>
                        ))
                      )}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* Tab 1: Performance */}
            {activeTab === 'performance' && (
              <div className="space-y-6">
                <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
                  <div className="p-8 border-b border-gray-100 bg-gray-50/50 flex justify-between items-center">
                    <div>
                      <h2 className="text-xl font-bold text-gray-900">Student Performance</h2>
                      <p className="text-gray-500 text-sm mt-1">Review quiz scores and paper grades.</p>
                    </div>
                    <div className="flex gap-4">
                      <select 
                        value={perfFilterClass} 
                        onChange={e => { setPerfFilterClass(e.target.value); setPerfFilterStudent('All'); }}
                        className="px-4 py-2 bg-white border border-gray-200 rounded-lg outline-none focus:ring-2 focus:ring-emerald-500"
                      >
                        <option value="All">All Classes</option>
                        {[6, 7, 8, 9, 10, 11, 12].map(c => <option key={c} value={c.toString()}>Class {c}</option>)}
                      </select>
                      <select 
                        value={perfFilterStudent} 
                        onChange={e => setPerfFilterStudent(e.target.value)}
                        className="px-4 py-2 bg-white border border-gray-200 rounded-lg outline-none focus:ring-2 focus:ring-emerald-500"
                      >
                        <option value="All">All Students</option>
                        {students.filter(s => perfFilterClass === 'All' || String(s.classLevel) === String(perfFilterClass)).map(s => (
                          <option key={s.id || s.email} value={s.id}>{s.name || s.email} (Class {s.classLevel || 'N/A'})</option>
                        ))}
                      </select>
                    </div>
                  </div>
                  
                  {/* Quiz Scores */}
                  <div className="p-6 bg-emerald-50/50 border-b border-gray-100">
                    <h3 className="font-bold text-gray-800 text-lg">Multiple Choice Quizzes</h3>
                  </div>
                  <div className="p-0">
                    <table className="w-full text-left border-collapse">
                      <thead>
                        <tr className="bg-gray-50 border-b border-gray-100 text-gray-500 text-sm">
                          <th className="px-8 py-4 font-semibold">Student Name</th>
                          <th className="px-8 py-4 font-semibold">Class / Subject</th>
                          <th className="px-8 py-4 font-semibold">Quiz Taken</th>
                          <th className="px-8 py-4 font-semibold">Score</th>
                          <th className="px-8 py-4 font-semibold text-right">Actions</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-gray-100 text-sm">
                        {loading ? (
                          <tr><td colSpan={5} className="text-center py-8 text-gray-500">Loading...</td></tr>
                        ) : submissions.filter(sub => (perfFilterClass === 'All' || String(sub.classLevel) === String(perfFilterClass)) && (perfFilterStudent === 'All' || sub.student_id === perfFilterStudent || sub.id === perfFilterStudent)).length === 0 ? (
                          <tr><td colSpan={5} className="text-center py-8 text-gray-500">No quiz submissions found.</td></tr>
                        ) : (
                          submissions.filter(sub => (perfFilterClass === 'All' || String(sub.classLevel) === String(perfFilterClass)) && (perfFilterStudent === 'All' || sub.student_id === perfFilterStudent || sub.id === perfFilterStudent)).map((sub, i) => (
                            <tr key={i} className="hover:bg-gray-50/50 transition-colors">
                              <td className="px-8 py-4 font-medium text-gray-900">{sub.student_name}</td>
                              <td className="px-8 py-4 text-gray-600">{sub.classLevel ? `Class ${sub.classLevel}` : 'Class -'} {sub.subject ? `- ${sub.subject}` : ''}</td>
                              <td className="px-8 py-4 font-medium">{sub.quiz_title}</td>
                              <td className="px-8 py-4">
                                <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-100 text-emerald-800">
                                  {sub.score} / {sub.total}
                                </span>
                              </td>
                              <td className="px-8 py-4 text-right">
                                <button
                                  onClick={() => handleDeleteQuizSubmission(sub.id)}
                                  className="text-sm bg-red-50 text-red-600 px-3 py-1 rounded hover:bg-red-100 font-medium border border-red-100 transition-colors"
                                >
                                  Delete
                                </button>
                              </td>
                            </tr>
                          ))
                        )}
                      </tbody>
                    </table>
                  </div>

                  {/* Paper Grades */}
                  <div className="p-6 bg-blue-50/50 border-y border-gray-100 mt-4">
                    <h3 className="font-bold text-gray-800 text-lg">Question Paper Grades</h3>
                  </div>
                  <div className="p-0">
                    <table className="w-full text-left border-collapse">
                      <thead>
                        <tr className="bg-gray-50 border-b border-gray-100 text-gray-500 text-sm">
                          <th className="px-8 py-4 font-semibold">Student Name</th>
                          <th className="px-8 py-4 font-semibold">Class / Subject</th>
                          <th className="px-8 py-4 font-semibold">Paper Title</th>
                          <th className="px-8 py-4 font-semibold">Marks</th>
                          <th className="px-8 py-4 font-semibold text-right">Actions</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-gray-100 text-sm">
                        {paperSubmissions.filter(sub => sub.status === 'graded' && (perfFilterClass === 'All' || String(sub.classLevel) === String(perfFilterClass)) && (perfFilterStudent === 'All' || sub.student_id === perfFilterStudent)).length === 0 ? (
                          <tr><td colSpan={5} className="text-center py-8 text-gray-500">No graded papers found.</td></tr>
                        ) : (
                          paperSubmissions.filter(sub => sub.status === 'graded' && (perfFilterClass === 'All' || String(sub.classLevel) === String(perfFilterClass)) && (perfFilterStudent === 'All' || sub.student_id === perfFilterStudent)).map((sub, i) => (
                            <tr key={i} className="hover:bg-gray-50/50 transition-colors">
                              <td className="px-8 py-4 font-medium text-gray-900">{sub.student_name}</td>
                              <td className="px-8 py-4 text-gray-600">{sub.classLevel ? `Class ${sub.classLevel}` : 'Class -'} {sub.subject ? `- ${sub.subject}` : ''}</td>
                              <td className="px-8 py-4 font-medium">{sub.paper_title}</td>
                              <td className="px-8 py-4">
                                <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-blue-100 text-blue-800">
                                  {sub.marks}
                                </span>
                              </td>
                              <td className="px-8 py-4 text-right">
                                <button
                                  onClick={() => handleDeletePaperSubmission(sub.id)}
                                  className="text-sm bg-red-50 text-red-600 px-3 py-1 rounded hover:bg-red-100 font-medium border border-red-100 transition-colors"
                                >
                                  Delete
                                </button>
                              </td>
                            </tr>
                          ))
                        )}
                      </tbody>
                    </table>
                  </div>
                </div>
              </div>
            )}

            {/* Tab 2: Create Quiz */}
            {activeTab === 'create_quiz' && (
              <div className="bg-white rounded-3xl shadow-sm border border-gray-100 p-8">
                <form onSubmit={handleCreateQuiz} className="space-y-6">
                  <div className="grid grid-cols-3 gap-6">
                    <div>
                      <label className="text-sm font-semibold text-gray-700">Quiz Title</label>
                      <input type="text" required value={quizTitle} onChange={e => setQuizTitle(e.target.value)} className="w-full mt-2 px-4 py-2 border rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none" />
                    </div>
                    <div>
                      <label className="text-sm font-semibold text-gray-700">Class</label>
                      <select value={quizClass} onChange={e => setQuizClass(e.target.value)} className="w-full mt-2 px-4 py-2 border rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none">
                        {[6,7,8,9,10,11,12].map(c => <option key={c} value={c}>Class {c}</option>)}
                      </select>
                    </div>
                    <div>
                      <label className="text-sm font-semibold text-gray-700">Subject</label>
                      <select value={quizSubject} onChange={e => setQuizSubject(e.target.value)} className="w-full mt-2 px-4 py-2 border rounded-lg focus:ring-2 focus:ring-emerald-500 outline-none">
                        {["Science", "Maths", "English", "Hindi", "Mathematics", "Social Science", "Sanskrit"].map(s => <option key={s} value={s}>{s}</option>)}
                      </select>
                    </div>
                  </div>

                  {questions.map((q, qIndex) => (
                    <div key={qIndex} className="p-6 bg-slate-50 border border-gray-200 rounded-xl space-y-4">
                      <div>
                        <label className="text-sm font-semibold text-gray-700">Question {qIndex + 1}</label>
                        <input type="text" required value={q.text} onChange={e => {
                          const newQ = [...questions];
                          newQ[qIndex].text = e.target.value;
                          setQuestions(newQ);
                        }} className="w-full mt-2 px-4 py-2 border rounded-lg outline-none" />
                      </div>
                      <div className="grid grid-cols-2 gap-4">
                        {[0, 1, 2, 3].map(optIndex => (
                          <div key={optIndex} className="flex items-center gap-2">
                            <input 
                              type="radio" 
                              name={`correct-${qIndex}`} 
                              checked={q.correctAnswerIndex === optIndex}
                              onChange={() => {
                                const newQ = [...questions];
                                newQ[qIndex].correctAnswerIndex = optIndex;
                                setQuestions(newQ);
                              }}
                            />
                            <input type="text" required placeholder={`Option ${optIndex + 1}`} value={q.options[optIndex]} onChange={e => {
                              const newQ = [...questions];
                              newQ[qIndex].options[optIndex] = e.target.value;
                              setQuestions(newQ);
                            }} className="w-full px-3 py-1 border rounded-lg text-sm outline-none" />
                          </div>
                        ))}
                      </div>
                    </div>
                  ))}
                  
                  <div className="flex gap-4">
                    <button type="button" onClick={addQuestion} className="px-6 py-2 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 font-bold text-sm">+ Add Question</button>
                    <button type="submit" className="px-6 py-2 bg-emerald-600 text-white rounded-lg hover:bg-emerald-700 font-bold text-sm">Publish Quiz</button>
                  </div>
                  {quizMessage && <p className="text-emerald-600 font-bold mt-4">{quizMessage}</p>}
                </form>
              </div>
            )}

            {/* Tab 3: Upload Paper */}
            {activeTab === 'upload_paper' && (
              <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
                <div className="p-8 border-b border-gray-100 bg-gray-50/50">
                  <h2 className="text-xl font-bold text-gray-900">Upload Question Paper</h2>
                  <p className="text-gray-500 text-sm mt-1">Provide a PDF question paper for your students to download and practice.</p>
                </div>
                <div className="p-8 max-w-xl">
                  <form onSubmit={handleUploadPaper} className="space-y-6">
                    <div className="space-y-2">
                      <label className="text-sm font-semibold text-gray-700">Paper Title</label>
                      <input type="text" required value={paperTitle} onChange={e => setPaperTitle(e.target.value)} placeholder="e.g., Half-Yearly Exam" className="w-full px-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:ring-2 focus:ring-emerald-500 outline-none" />
                    </div>
                    <div className="grid grid-cols-2 gap-4">
                      <div className="space-y-2">
                        <label className="text-sm font-semibold text-gray-700">Class</label>
                        <select value={paperClass} onChange={e => setPaperClass(e.target.value)} className="w-full px-4 py-3 bg-gray-50 border border-gray-200 rounded-xl outline-none">
                          {[6,7,8,9,10,11,12].map(c => <option key={c} value={c}>Class {c}</option>)}
                        </select>
                      </div>
                      <div className="space-y-2">
                        <label className="text-sm font-semibold text-gray-700">Subject</label>
                        <select value={paperSubject} onChange={e => setPaperSubject(e.target.value)} className="w-full px-4 py-3 bg-gray-50 border border-gray-200 rounded-xl outline-none">
                          {["Science", "Maths", "English", "Hindi", "Mathematics", "Social Science", "Sanskrit"].map(s => <option key={s} value={s}>{s}</option>)}
                        </select>
                      </div>
                    </div>
                    <div className="space-y-2">
                      <label className="text-sm font-semibold text-gray-700">Document (PDF)</label>
                      <input type="file" required onChange={e => setPaperFile(e.target.files?.[0] || null)} className="w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-emerald-50 file:text-emerald-700" />
                    </div>
                    <button type="submit" className="w-full py-4 bg-emerald-600 hover:bg-emerald-700 text-white font-bold rounded-xl shadow-md">Publish Question Paper</button>
                    {paperMessage && <p className="text-emerald-600 font-bold text-center mt-2">{paperMessage}</p>}
                  </form>
                </div>
              </div>
            )}

            {/* Tab: Paper Submissions */}
            {activeTab === 'paper_submissions' && (
              <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
                <div className="p-8 border-b border-gray-100 bg-gray-50/50">
                  <h2 className="text-xl font-bold text-gray-900">Paper Submissions</h2>
                  <p className="text-gray-500 text-sm mt-1">Grade student answer sheets.</p>
                </div>
                <div className="p-0">
                  <table className="w-full text-left border-collapse">
                    <thead>
                      <tr className="bg-gray-50 border-b border-gray-100 text-gray-500 text-sm">
                        <th className="px-8 py-4 font-semibold">Student</th>
                        <th className="px-8 py-4 font-semibold">Paper</th>
                        <th className="px-8 py-4 font-semibold">Answer Sheet</th>
                        <th className="px-8 py-4 font-semibold">Marks</th>
                        <th className="px-8 py-4 font-semibold">Save</th>
                        <th className="px-8 py-4 font-semibold">Delete</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-100 text-sm">
                      {paperSubmissions.length === 0 ? (
                        <tr><td colSpan={6} className="text-center py-8 text-gray-500">No submissions found.</td></tr>
                      ) : (
                        paperSubmissions.map((sub, i) => (
                          <tr key={i} className="hover:bg-gray-50/50 transition-colors">
                            <td className="px-8 py-4 font-medium text-gray-900">{sub.student_name}</td>
                            <td className="px-8 py-4 text-gray-600">{sub.paper_title}</td>
                            <td className="px-8 py-4">
                              <a href={`http://localhost:8000/downloads/answers/${sub.filename}`} target="_blank" rel="noreferrer" className="text-emerald-600 hover:underline font-medium">View PDF</a>
                            </td>
                            <td className="px-8 py-4">
                              {sub.status === 'graded' ? (
                                <span className="font-bold text-gray-900">{sub.marks}</span>
                              ) : (
                                <input 
                                  type="text" 
                                  placeholder="e.g. 85/100" 
                                  className="w-24 px-2 py-1 border rounded outline-none focus:ring-1 focus:ring-emerald-500"
                                  value={marksInput[sub.id] || ''}
                                  onChange={e => setMarksInput({...marksInput, [sub.id]: e.target.value})}
                                />
                              )}
                            </td>
                            <td className="px-8 py-4">
                              {sub.status !== 'graded' && (
                                <button 
                                  onClick={() => handleGradeSubmission(sub.id)}
                                  className="text-sm bg-emerald-600 text-white px-3 py-1 rounded hover:bg-emerald-700"
                                >
                                  Save Marks
                                </button>
                              )}
                            </td>
                            <td className="px-8 py-4">
                              <button
                                onClick={() => handleDeletePaperSubmission(sub.id)}
                                className="text-sm bg-red-50 text-red-600 px-3 py-1 rounded hover:bg-red-100 font-medium border border-red-100"
                              >
                                Delete
                              </button>
                            </td>
                          </tr>
                        ))
                      )}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* Tab: Manage Quizzes */}
            {activeTab === 'manage_quizzes' && (
              <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
                <div className="p-8 border-b border-gray-100 bg-gray-50/50 flex justify-between items-center">
                  <div>
                    <h2 className="text-xl font-bold text-gray-900">Manage Quizzes</h2>
                    <p className="text-gray-500 text-sm mt-1">View and delete existing quizzes.</p>
                  </div>
                  <div className="flex gap-4">
                    <select value={manageQuizClass} onChange={e => setManageQuizClass(e.target.value)} className="px-4 py-2 border rounded-lg outline-none focus:ring-2 focus:ring-emerald-500">
                      {[6,7,8,9,10,11,12].map(c => <option key={c} value={c}>Class {c}</option>)}
                    </select>
                    <select value={manageQuizSubject} onChange={e => setManageQuizSubject(e.target.value)} className="px-4 py-2 border rounded-lg outline-none focus:ring-2 focus:ring-emerald-500">
                      {["Science", "Maths", "English", "Hindi", "Mathematics", "Social Science", "Sanskrit"].map(s => <option key={s} value={s}>{s}</option>)}
                    </select>
                  </div>
                </div>
                <div className="p-0">
                  <table className="w-full text-left border-collapse">
                    <thead>
                      <tr className="bg-gray-50 border-b border-gray-100 text-gray-500 text-sm">
                        <th className="px-8 py-4 font-semibold">Quiz Title</th>
                        <th className="px-8 py-4 font-semibold">Questions</th>
                        <th className="px-8 py-4 font-semibold">Actions</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-100 text-sm">
                      {quizzes.length === 0 ? (
                        <tr><td colSpan={3} className="text-center py-8 text-gray-500">No quizzes found.</td></tr>
                      ) : (
                        quizzes.map((q, i) => (
                          <tr key={i} className="hover:bg-gray-50/50 transition-colors">
                            <td className="px-8 py-4 font-medium text-gray-900">{q.title}</td>
                            <td className="px-8 py-4 text-gray-600">{q.questions.length} Qs</td>
                            <td className="px-8 py-4 flex gap-3">
                              <button onClick={() => {
                                setActiveTab('create_quiz');
                                setQuizTitle(q.title);
                                setQuizClass(q.classLevel.toString());
                                setQuizSubject(q.subject);
                                setQuestions(q.questions);
                                setEditingQuizId(q.id);
                              }} className="text-blue-500 hover:text-blue-700 font-medium">Edit</button>
                              <button onClick={() => handleDeleteQuiz(q.id)} className="text-red-500 hover:text-red-700 font-medium">Delete</button>
                            </td>
                          </tr>
                        ))
                      )}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* Tab: Manage Papers */}
            {activeTab === 'manage_papers' && (
              <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
                <div className="p-8 border-b border-gray-100 bg-gray-50/50 flex justify-between items-center">
                  <div>
                    <h2 className="text-xl font-bold text-gray-900">Manage Question Papers</h2>
                    <p className="text-gray-500 text-sm mt-1">View, edit, and delete uploaded papers.</p>
                  </div>
                  <div className="flex gap-4">
                    <select value={managePaperClass} onChange={e => setManagePaperClass(e.target.value)} className="px-4 py-2 border rounded-lg outline-none focus:ring-2 focus:ring-emerald-500">
                      {[6,7,8,9,10,11,12].map(c => <option key={c} value={c}>Class {c}</option>)}
                    </select>
                    <select value={managePaperSubject} onChange={e => setManagePaperSubject(e.target.value)} className="px-4 py-2 border rounded-lg outline-none focus:ring-2 focus:ring-emerald-500">
                      {["Science", "Maths", "English", "Hindi", "Mathematics", "Social Science", "Sanskrit"].map(s => <option key={s} value={s}>{s}</option>)}
                    </select>
                  </div>
                </div>
                <div className="p-0">
                  <table className="w-full text-left border-collapse">
                    <thead>
                      <tr className="bg-gray-50 border-b border-gray-100 text-gray-500 text-sm">
                        <th className="px-8 py-4 font-semibold">Paper Title</th>
                        <th className="px-8 py-4 font-semibold">Filename</th>
                        <th className="px-8 py-4 font-semibold">Actions</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-gray-100 text-sm">
                      {managePapers.length === 0 ? (
                        <tr><td colSpan={3} className="text-center py-8 text-gray-500">No papers found.</td></tr>
                      ) : (
                        managePapers.map((p, i) => (
                          <tr key={i} className="hover:bg-gray-50/50 transition-colors">
                            <td className="px-8 py-4 font-medium text-gray-900">
                              {editingPaperId === p.id ? (
                                <div className="flex flex-col gap-2">
                                  <input type="text" value={editingPaperTitle} onChange={e => setEditingPaperTitle(e.target.value)} className="border px-2 py-1 rounded w-full" />
                                  <input type="file" accept=".pdf" onChange={e => setEditingPaperFile(e.target.files?.[0] || null)} className="text-xs" />
                                  <div className="flex gap-2 mt-1">
                                    <button onClick={() => handleUpdatePaper(p.id)} className="bg-emerald-500 text-white px-3 py-1 rounded text-xs font-bold">Save</button>
                                    <button onClick={() => { setEditingPaperId(null); setEditingPaperFile(null); }} className="bg-gray-300 text-gray-800 px-3 py-1 rounded text-xs font-bold">Cancel</button>
                                  </div>
                                </div>
                              ) : p.title}
                            </td>
                            <td className="px-8 py-4 text-gray-600">
                              <a href={`http://localhost:8000/downloads/papers/${p.id}_${p.filename}`} target="_blank" rel="noreferrer" className="text-blue-500 hover:underline">{p.filename}</a>
                            </td>
                            <td className="px-8 py-4 flex gap-3">
                              {editingPaperId !== p.id && (
                                <button onClick={() => { setEditingPaperId(p.id); setEditingPaperTitle(p.title); }} className="text-blue-500 hover:text-blue-700 font-medium">Edit</button>
                              )}
                              <button onClick={() => handleDeletePaper(p.id)} className="text-red-500 hover:text-red-700 font-medium">Delete</button>
                            </td>
                          </tr>
                        ))
                      )}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* Tab: Chat History */}
            {activeTab === 'history' && (
              <div className="space-y-6">
                <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
                  <div className="p-8 border-b border-gray-100 bg-gray-50/50 flex justify-between items-center">
                    <div>
                      <h2 className="text-xl font-bold text-gray-900">Student Chat History</h2>
                      <p className="text-gray-500 text-sm mt-1">Review questions asked by students to EduBOT.</p>
                    </div>
                    <div className="flex gap-4">
                      <select 
                        value={chatHistoryClass} 
                        onChange={e => { setChatHistoryClass(e.target.value); setChatHistoryStudent(''); }}
                        className="px-4 py-2 bg-white border border-gray-200 rounded-lg outline-none focus:ring-2 focus:ring-emerald-500"
                      >
                        <option value="All">All Classes</option>
                        {[6, 7, 8, 9, 10, 11, 12].map(c => <option key={c} value={c.toString()}>Class {c}</option>)}
                      </select>
                      <select 
                        value={chatHistoryStudent} 
                        onChange={e => setChatHistoryStudent(e.target.value)}
                        className="px-4 py-2 bg-white border border-gray-200 rounded-lg outline-none focus:ring-2 focus:ring-emerald-500 min-w-[220px]"
                      >
                        <option value="">Select a Student...</option>
                        {students.filter(s => chatHistoryClass === 'All' || String(s.classLevel) === String(chatHistoryClass)).map(s => (
                          <option key={s.id || s.email} value={s.id}>{s.name || s.email} (Class {s.classLevel || 'N/A'})</option>
                        ))}
                      </select>
                    </div>
                  </div>
                  <div className="p-8 space-y-6 bg-gray-50/30">
                    {!chatHistoryStudent ? (
                      <p className="text-gray-500 text-center py-8">Please select a student to view their chat history.</p>
                    ) : chatHistory.length === 0 ? (
                      <p className="text-gray-500 text-center py-8">No history found for this student.</p>
                    ) : chatHistory.map((h, i) => (
                      <div key={i} className="border border-gray-100 bg-white rounded-2xl p-6 space-y-4 shadow-sm">
                        <div className="flex justify-between items-center text-sm">
                          <span className="bg-blue-50 text-blue-700 px-3 py-1 rounded-full font-bold">{h.subject}</span>
                          <span className="text-gray-400 font-medium">{new Date(h.timestamp).toLocaleString()}</span>
                        </div>
                        <div>
                          <p className="font-bold text-gray-800 mb-2 flex items-start gap-2">
                            <span className="text-blue-600">Q:</span> {h.question}
                          </p>
                          <div className="text-gray-600 bg-gray-50 p-4 rounded-xl border border-gray-100 whitespace-pre-wrap">
                            <span className="font-bold text-emerald-600 mb-1 block">EduBOT:</span>
                            {h.answer}
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            )}

            {/* Tab: Support Tickets */}
                        {activeTab === 'support' && (
              <div className="space-y-6">
                <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
                  {!selectedTicketId ? (
                    <>
                      <div className="p-8 border-b border-gray-100 bg-gray-50/50">
                        <h2 className="text-xl font-bold text-gray-900">Support Tickets</h2>
                        <p className="text-gray-500 text-sm mt-1">Manage and respond to student inquiries.</p>
                      </div>
                      <div className="divide-y divide-gray-100 bg-white">
                        {tickets.length === 0 ? <p className="text-gray-500 text-center py-10">No active support tickets.</p> : tickets.map((t, i) => (
                          <div key={i} onClick={() => setSelectedTicketId(t.id)} className={`p-6 cursor-pointer hover:bg-gray-50 transition-colors ${t.status === 'resolved' ? 'opacity-70' : ''}`}>
                            <div className="flex justify-between items-start mb-2">
                              <div>
                                <h3 className="font-bold text-lg text-gray-900">{t.subject}</h3>
                                <p className="text-xs text-gray-500 mt-1 font-medium tracking-wide">TICKET #{t.id} &bull; STUDENT: {t.student_name} ({t.student_email})</p>
                              </div>
                              <span className={t.status === 'open' ? 'text-blue-600 font-bold text-sm' : 'text-emerald-600 font-bold text-sm'}>{t.status.toUpperCase()}</span>
                            </div>
                            <p className="text-sm text-gray-600 line-clamp-1">{t.history[t.history.length - 1]?.body}</p>
                          </div>
                        ))}
                      </div>
                    </>
                  ) : (
                    <>
                      <div className="p-6 border-b border-gray-100 bg-gray-50/50 flex justify-between items-center">
                        <div>
                          <button onClick={() => setSelectedTicketId(null)} className="text-sm text-emerald-600 hover:underline mb-2 font-medium flex items-center">&larr; Back to Tickets</button>
                          <h2 className="text-xl font-bold text-gray-900">{tickets.find(t => t.id === selectedTicketId)?.subject}</h2>
                          <p className="text-xs text-gray-500 mt-1 font-medium tracking-wide">TICKET #{selectedTicketId} &bull; STUDENT: {tickets.find(t => t.id === selectedTicketId)?.student_name} ({tickets.find(t => t.id === selectedTicketId)?.student_email})</p>
                        </div>
                        {tickets.find(t => t.id === selectedTicketId)?.status === 'open' && (
                          <button onClick={() => {handleResolveTicket(selectedTicketId); setSelectedTicketId(null);}} className="bg-emerald-100 text-emerald-800 text-xs px-4 py-2 rounded-full font-bold hover:bg-emerald-200 transition-colors shadow-sm">Mark Resolved</button>
                        )}
                      </div>
                      <div className="p-8 space-y-6 bg-gray-50">
                        <div className="space-y-4 pt-2">
                          {tickets.find(t => t.id === selectedTicketId)?.history.map((msg: any, idx: number) => (
                            <div key={idx} className={`p-4 rounded-xl text-sm ${msg.sender_role === 'teacher' ? 'bg-emerald-50 ml-12 border border-emerald-100' : 'bg-white mr-12 border border-gray-200 shadow-sm'}`}>
                              <div className="flex justify-between items-center mb-2">
                                <span className="font-bold text-gray-800">{msg.sender_name} <span className="text-xs font-normal text-gray-500">({msg.sender_role})</span></span>
                                <span className="text-xs text-gray-400 font-medium">{new Date(msg.timestamp).toLocaleString()}</span>
                              </div>
                              <p className="text-gray-700 leading-relaxed">{msg.body}</p>
                            </div>
                          ))}
                        </div>

                        {tickets.find(t => t.id === selectedTicketId)?.status === 'open' && (
                          <div className="flex gap-3 mt-6 pt-4 border-t border-gray-100">
                            <input 
                              type="text" 
                              value={ticketReplyBody[selectedTicketId] || ''} 
                              onChange={e => setTicketReplyBody({...ticketReplyBody, [selectedTicketId]: e.target.value})} 
                              placeholder="Type your response..." 
                              className="flex-1 border border-gray-200 p-3 rounded-xl outline-none focus:ring-2 focus:ring-emerald-500 bg-white" 
                              onKeyDown={e => { if (e.key === 'Enter') handleReplyTicket(selectedTicketId); }}
                            />
                            <button onClick={() => handleReplyTicket(selectedTicketId)} className="bg-emerald-600 text-white px-6 py-3 rounded-xl font-bold hover:bg-emerald-700 shadow-sm">Reply</button>
                          </div>
                        )}
                      </div>
                    </>
                  )}
                </div>
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}

