'use client';
import { useState, useRef, useEffect } from 'react';
import { useRouter } from 'next/navigation';

export default function StudentDashboard() {
  const router = useRouter();
  const [messages, setMessages] = useState<{sender: 'user' | 'bot', text: string}[]>([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [activeSubject, setActiveSubject] = useState('Science');
  const chatContainerRef = useRef<HTMLDivElement>(null);
  const [studentContext, setStudentContext] = useState<{name: string, classLevel: number, initials: string} | null>(null);

  // New modules states
  const [activeTab, setActiveTab] = useState('chat'); // chat, quizzes, papers, materials
  const [tabHistory, setTabHistory] = useState<string[]>(['chat']);
  const [isBackNav, setIsBackNav] = useState(false);
  const [quizzes, setQuizzes] = useState<any[]>([]);
  const [papers, setPapers] = useState<any[]>([]);
  const [materials, setMaterials] = useState<any[]>([]);

  useEffect(() => {
    if (isBackNav) {
      setIsBackNav(false);
    } else {
      setTabHistory(prev => {
        if (prev[prev.length - 1] === activeTab) return prev;
        return [...prev, activeTab];
      });
    }
    
    // Refresh tab-specific data
    const token = sessionStorage.getItem('token');
    if (token && studentContext) {
      if (activeTab === 'history') {
        fetch('http://localhost:8000/api/chat/history', { headers: { 'Authorization': `Bearer ${token}` } })
          .then(r => r.json()).then(data => Array.isArray(data) && setChatHistory(data)).catch(()=>{});
      } else if (activeTab === 'support') {
        fetch('http://localhost:8000/api/support/', { headers: { 'Authorization': `Bearer ${token}` } })
          .then(r => r.json()).then(data => Array.isArray(data) && setTickets(data)).catch(()=>{});
      } else if (activeTab === 'quizzes') {
        fetch(`http://localhost:8000/api/assessments/quiz?classLevel=${studentContext.classLevel}&subject=${activeSubject}`, { headers: {'Authorization': `Bearer ${token}`} })
          .then(r => r.json()).then(data => Array.isArray(data) && setQuizzes(data)).catch(()=>{});
      } else if (activeTab === 'papers') {
        fetch(`http://localhost:8000/api/assessments/paper?classLevel=${studentContext.classLevel}&subject=${activeSubject}`, { headers: {'Authorization': `Bearer ${token}`} })
          .then(r => r.json()).then(data => Array.isArray(data) && setPapers(data)).catch(()=>{});
      } else if (activeTab === 'materials') {
        fetch(`http://localhost:8000/api/materials/student?classLevel=${studentContext.classLevel}&subject=${activeSubject}`, { headers: {'Authorization': `Bearer ${token}`} })
          .then(r => r.json()).then(data => Array.isArray(data) && setMaterials(data)).catch(()=>{});
      }
    }
  }, [activeTab, studentContext, activeSubject]);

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
  
  // Quiz Taking State
  const [activeQuiz, setActiveQuiz] = useState<any>(null);
  const [quizAnswers, setQuizAnswers] = useState<number[]>([]);
  const [quizScore, setQuizScore] = useState<{score: number, total: number} | null>(null);

  // Paper Answer Upload State
  const [answerFiles, setAnswerFiles] = useState<Record<string, File>>({});
  const [uploadStatus, setUploadStatus] = useState<Record<string, string>>({});
  const [chatHistory, setChatHistory] = useState<any[]>([]);
  const [tickets, setTickets] = useState<any[]>([]);
  const [ticketSubject, setTicketSubject] = useState('');
  const [ticketBody, setTicketBody] = useState('');
  const [selectedTicketId, setSelectedTicketId] = useState<string | null>(null);
  const [ticketTeacherId, setTicketTeacherId] = useState('');
  const [ticketReplyBody, setTicketReplyBody] = useState<Record<string, string>>({});
  const [teachers, setTeachers] = useState<any[]>([]);
  const [paperSubmissions, setPaperSubmissions] = useState<any[]>([]);

  const handleCreateTicket = async (e: React.FormEvent) => {
    e.preventDefault();
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch('http://localhost:8000/api/support/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${token}` },
        body: JSON.stringify({ teacher_id: ticketTeacherId, subject: ticketSubject, body: ticketBody })
      });
      if (res.ok) {
        setTicketSubject('');
        setTicketBody('');
        fetch('http://localhost:8000/api/support/', {
            headers: { 'Authorization': `Bearer ${token}` }
        }).then(r => r.json()).then(data => Array.isArray(data) && setTickets(data));
      }
    } catch(e) {}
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
        fetch('http://localhost:8000/api/support/', {
            headers: { 'Authorization': `Bearer ${token}` }
        }).then(r => r.json()).then(data => Array.isArray(data) && setTickets(data));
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
      if (res.ok) {
        fetch('http://localhost:8000/api/support/', {
            headers: { 'Authorization': `Bearer ${token}` }
        }).then(r => r.json()).then(data => Array.isArray(data) && setTickets(data));
      }
    } catch(e) {}
  };

  const getPaperSubmission = (paperId: string) => {
    return paperSubmissions.find(s => s.paper_id === paperId);
  };

  const handleUploadAnswer = async (paperId: string) => {
    const file = answerFiles[paperId];
    if (!file) return;
    
    setUploadStatus(prev => ({...prev, [paperId]: 'Uploading...'}));
    const token = sessionStorage.getItem('token');
    const formData = new FormData();
    formData.append('file', file);
    
    try {
      const res = await fetch(`http://localhost:8000/api/assessments/paper/${paperId}/submit`, {
        method: 'POST',
        headers: { 'Authorization': `Bearer ${token}` },
        body: formData
      });
      if (res.ok) {
        setUploadStatus(prev => ({...prev, [paperId]: 'Uploaded successfully!'}));
        setAnswerFiles(prev => {
          const newFiles = {...prev};
          delete newFiles[paperId];
          return newFiles;
        });
      } else {
        const err = await res.json().catch(() => ({detail: 'Error'}));
        setUploadStatus(prev => ({...prev, [paperId]: `Failed: ${JSON.stringify(err.detail)}`}));
      }
    } catch (e: any) {
      setUploadStatus(prev => ({...prev, [paperId]: `Error: ${e.message}`}));
    }
  };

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
      if (payload.role !== 'student') {
        router.push('/login');
      } else {
        const name = payload.name || 'Student';
        const classLevel = parseInt(payload.classLevel) || 6;
        setStudentContext({
          name: name,
          classLevel: classLevel,
          initials: name.substring(0, 2).toUpperCase()
        });
        
        // Fetch resources on load based on subject and class
        fetchResources(token, classLevel, activeSubject);
      }
    } catch (e) {
      router.push('/login');
    }
  }, [router, activeSubject]);

  const fetchResources = async (token: string, classLevel: number, subject: string) => {
    try {
      const [qRes, pRes, mRes] = await Promise.all([
        fetch(`http://localhost:8000/api/assessments/quiz?classLevel=${classLevel}&subject=${subject}`, { headers: {'Authorization': `Bearer ${token}`} }),
        fetch(`http://localhost:8000/api/assessments/paper?classLevel=${classLevel}&subject=${subject}`, { headers: {'Authorization': `Bearer ${token}`} }),
        fetch(`http://localhost:8000/api/materials/student?classLevel=${classLevel}&subject=${subject}`, { headers: {'Authorization': `Bearer ${token}`} })
      ]);
      
      if (qRes.ok) setQuizzes(await qRes.json());
      if (pRes.ok) setPapers(await pRes.json());
      if (mRes.ok) setMaterials(await mRes.json());

      // Fetch Chat History
      fetch('http://localhost:8000/api/chat/history', {
        headers: { 'Authorization': `Bearer ${token}` }
      }).then(r => r.json()).then(data => Array.isArray(data) && setChatHistory(data)).catch(()=>{});

      // Fetch Support Tickets
      fetch('http://localhost:8000/api/support/', {
        headers: { 'Authorization': `Bearer ${token}` }
      }).then(r => r.json()).then(data => Array.isArray(data) && setTickets(data)).catch(()=>{});

      // Fetch Teachers
      fetch('http://localhost:8000/api/support/teachers', {
        headers: { 'Authorization': `Bearer ${token}` }
      }).then(r => r.json()).then(t => {
          if (!Array.isArray(t)) return;
          setTeachers(t);
          if (t.length > 0) setTicketTeacherId(t[0].id);
      }).catch(()=>{});
      
      // Fetch Paper Submissions (to show marks)
      fetch('http://localhost:8000/api/assessments/paper/submissions', {
        headers: { 'Authorization': `Bearer ${token}` }
      }).then(r => r.json()).then(data => Array.isArray(data) && setPaperSubmissions(data)).catch(()=>{});
    } catch (e) {
      console.error(e);
    }
  };

  useEffect(() => {
    if (chatContainerRef.current) {
      chatContainerRef.current.scrollTop = chatContainerRef.current.scrollHeight;
    }
  }, [messages, loading]);

  const handleAsk = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim() || !studentContext) return;

    const userMsg = input.trim();
    setMessages(prev => [...prev, { sender: 'user', text: userMsg }]);
    setInput('');
    setLoading(true);

    try {
      const token = sessionStorage.getItem('token');
      const res = await fetch('http://localhost:8000/api/chat/ask', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          question: userMsg,
          classLevel: studentContext.classLevel,
          subject: activeSubject
        })
      });

      if (res.ok) {
        const data = await res.json();
        setMessages(prev => [...prev, { sender: 'bot', text: data.answer }]);
      } else {
        const err = await res.json();
        setMessages(prev => [...prev, { sender: 'bot', text: `Error: ${err.detail}` }]);
      }
    } catch (err: any) {
      setMessages(prev => [...prev, { sender: 'bot', text: `Error: ${err.message}` }]);
    } finally {
      setLoading(false);
    }
  };

  const submitQuiz = async () => {
    if (!activeQuiz) return;
    const token = sessionStorage.getItem('token');
    try {
      const res = await fetch(`http://localhost:8000/api/assessments/quiz/${activeQuiz.id}/submit`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({ answers: quizAnswers })
      });
      if (res.ok) {
        const data = await res.json();
        setQuizScore({ score: data.score, total: data.total });
      }
    } catch (err) {}
  };

  if (!studentContext) return null;

  return (
    <div className="flex h-screen bg-slate-50 font-sans">
      {/* Sidebar */}
      <aside className="w-64 bg-slate-900 text-slate-300 flex flex-col hidden md:flex">
        <div className="h-16 flex items-center px-6 border-b border-slate-800">
          <span className="text-xl font-bold text-white tracking-tight">EduBOT</span>
        </div>
        
        <div className="p-4">
          <label className="text-xs uppercase font-bold tracking-wider text-slate-500 mb-2 block">Active Subject</label>
          <select 
            value={activeSubject}
            onChange={(e) => setActiveSubject(e.target.value)}
            className="w-full bg-slate-800 border-none text-slate-200 rounded-lg py-2 px-3 focus:ring-2 focus:ring-blue-500 outline-none"
          >
            {["Hindi", "English", "Mathematics", "Science", "Social Science", "Sanskrit"].map(sub => (
              <option key={sub} value={sub}>{sub}</option>
            ))}
          </select>
        </div>

        <nav className="flex-1 py-4 px-4 space-y-1">
          <button onClick={() => setActiveTab('chat')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'chat' ? 'bg-blue-600/10 text-blue-400' : 'hover:bg-slate-800'}`}>
            Chat
          </button>
          <button onClick={() => setActiveTab('quizzes')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'quizzes' ? 'bg-blue-600/10 text-blue-400' : 'hover:bg-slate-800'}`}>
            Quizzes
          </button>
          <button onClick={() => setActiveTab('papers')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'papers' ? 'bg-blue-600/10 text-blue-400' : 'hover:bg-slate-800'}`}>
            Question Papers
          </button>
          <button onClick={() => setActiveTab('materials')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'materials' ? 'bg-blue-600/10 text-blue-400' : 'hover:bg-slate-800'}`}>
            Study Materials
          </button>
          <button onClick={() => setActiveTab('history')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'history' ? 'bg-indigo-600/10 text-indigo-400' : 'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
            My Question History
          </button>
          <button onClick={() => setActiveTab('support')} className={`w-full flex items-center px-4 py-3 rounded-lg font-medium transition-colors ${activeTab === 'support' ? 'bg-indigo-600/10 text-indigo-400' : 'hover:bg-slate-800'}`}>
            <svg className="w-5 h-5 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>
            Support Tickets
          </button>
        </nav>

        <div className="p-4 border-t border-slate-800 flex items-center gap-3">
          <div className="w-10 h-10 rounded-full bg-gradient-to-tr from-blue-500 to-indigo-500 flex items-center justify-center text-white font-bold shadow-md">
            {studentContext.initials}
          </div>
          <div className="flex-1 min-w-0">
            <div className="text-sm font-bold text-white truncate">{studentContext.name}</div>
            <div className="text-xs text-slate-400">Class {studentContext.classLevel}</div>
          </div>
          <button onClick={() => { sessionStorage.removeItem('token'); router.push('/'); }} className="text-slate-400 hover:text-white" title="Log Out">
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path></svg>
          </button>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 flex flex-col relative">
        <header className="h-16 bg-white border-b border-gray-200 flex items-center px-4 md:px-8 shadow-sm z-10 justify-between md:justify-start">
          <div className="flex items-center gap-3">
            <button 
              onClick={handleBack} 
              disabled={tabHistory.length <= 1}
              className="w-8 h-8 flex items-center justify-center rounded-full bg-gray-100 hover:bg-gray-200 disabled:opacity-50 disabled:cursor-not-allowed transition-colors mr-2"
              title="Go Back"
            >
              <svg className="w-5 h-5 text-gray-700" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M15 19l-7-7 7-7"></path></svg>
            </button>
            <div className="w-8 h-8 rounded-full bg-blue-100 flex items-center justify-center text-blue-700">
              <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"></path></svg>
            </div>
            <span className="font-bold text-gray-800 text-lg">
              {activeTab === 'chat' ? `${activeSubject} Tutor` : activeTab === 'quizzes' ? `${activeSubject} Quizzes` : activeTab === 'papers' ? 'Question Papers' : activeTab === 'history' ? 'Chat History' : activeTab === 'support' ? 'Support Tickets' : 'Syllabus Materials'}
            </span>
          </div>
        </header>

        {activeTab === 'chat' && (
          <>
            <div ref={chatContainerRef} className="flex-1 overflow-y-auto p-4 md:p-8 space-y-6 bg-white">
              {messages.length === 0 && (
                <div className="flex flex-col items-center justify-center h-full text-center max-w-md mx-auto">
                  <div className="w-20 h-20 bg-blue-50 rounded-full flex items-center justify-center mb-6">
                    <span className="text-4xl">Hi!</span>
                  </div>
                  <h2 className="text-2xl font-bold text-gray-800 mb-2">Hi {studentContext.name.split(' ')[0]}!</h2>
                  <p className="text-gray-500">I am EduBOT, your {activeSubject} tutor. I can answer any questions based on your Class {studentContext.classLevel} syllabus.</p>
                </div>
              )}

              <div className="max-w-4xl mx-auto space-y-6">
                {messages.map((msg, i) => (
                  <div key={i} className={`flex gap-4 ${msg.sender === 'user' ? 'flex-row-reverse' : ''}`}>
                    <div className={`w-8 h-8 md:w-10 md:h-10 rounded-full flex-shrink-0 flex items-center justify-center text-white font-bold shadow-sm ${msg.sender === 'user' ? 'bg-gradient-to-tr from-blue-500 to-indigo-500' : 'bg-blue-600'}`}>
                      {msg.sender === 'user' ? studentContext.initials : 'EB'}
                    </div>
                    <div className={`max-w-[85%] md:max-w-[75%] p-4 rounded-2xl ${msg.sender === 'user' ? 'bg-blue-600 text-white rounded-tr-none shadow-md' : 'bg-gray-50 text-gray-800 rounded-tl-none border border-gray-100 shadow-sm'}`}>
                      <p className="whitespace-pre-wrap leading-relaxed">{msg.text}</p>
                    </div>
                  </div>
                ))}

                {loading && (
                  <div className="flex gap-4">
                    <div className="w-8 h-8 md:w-10 md:h-10 rounded-full bg-blue-600 flex-shrink-0 flex items-center justify-center text-white font-bold">
                      <svg className="w-5 h-5 animate-pulse" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M5 12h14M12 5l7 7-7 7"></path></svg>
                    </div>
                    <div className="flex-1 space-y-2">
                      <div className="text-gray-500 bg-gray-50 p-4 rounded-2xl rounded-tl-none border border-gray-100 w-fit flex gap-1">
                        <span className="animate-bounce">.</span><span className="animate-bounce" style={{animationDelay: '0.2s'}}>.</span><span className="animate-bounce" style={{animationDelay: '0.4s'}}>.</span>
                      </div>
                    </div>
                  </div>
                )}
                
                <div className="h-40 flex-shrink-0"></div>
              </div>
            </div>

            <div className="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-white via-white to-transparent pt-6 pb-6 px-4 md:px-8 pointer-events-none">
              <div className="max-w-3xl mx-auto relative shadow-lg rounded-2xl bg-white border border-gray-200 focus-within:border-blue-500 focus-within:ring-1 focus-within:ring-blue-500 transition-all pointer-events-auto">
                <form onSubmit={handleAsk} className="flex items-end p-2 gap-2">
                  <textarea 
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyDown={(e) => {
                      if (e.key === 'Enter' && !e.shiftKey) {
                        e.preventDefault();
                        handleAsk(e);
                      }
                    }}
                    placeholder={`Ask a question about ${activeSubject}...`}
                    className="flex-1 max-h-32 min-h-[44px] bg-transparent border-none focus:ring-0 resize-none py-3 px-4 text-gray-700 placeholder-gray-400 outline-none"
                    rows={1}
                  />
                  <button 
                    type="submit" 
                    disabled={!input.trim() || loading}
                    className="p-3 bg-blue-600 text-white rounded-xl hover:bg-blue-700 disabled:opacity-50 disabled:hover:bg-blue-600 transition-colors shadow-sm mb-0.5"
                  >
                    <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8"></path></svg>
                  </button>
                </form>
              </div>
            </div>
          </>
        )}

        {/* QUIZZES TAB */}
        {activeTab === 'quizzes' && (
          <div className="flex-1 overflow-y-auto p-8 bg-slate-50">
            <div className="max-w-4xl mx-auto">
              {!activeQuiz ? (
                <div className="grid gap-6">
                  {quizzes.length === 0 ? <p className="text-gray-500 text-center py-10">No quizzes available for {activeSubject} Class {studentContext.classLevel}.</p> : null}
                  {quizzes.map((q, i) => (
                    <div key={i} className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 flex justify-between items-center">
                      <div>
                        <h3 className="font-bold text-lg text-gray-800">{q.title}</h3>
                        <p className="text-gray-500 text-sm">{q.questions.length} Questions</p>
                      </div>
                      <button onClick={() => {
                        setActiveQuiz(q);
                        setQuizAnswers(new Array(q.questions.length).fill(-1));
                        setQuizScore(null);
                      }} className="px-6 py-2 bg-blue-600 text-white font-bold rounded-lg hover:bg-blue-700">Start Quiz</button>
                    </div>
                  ))}
                </div>
              ) : quizScore ? (
                <div className="bg-white p-12 rounded-3xl shadow-sm border border-gray-100 text-center">
                  <h2 className="text-3xl font-bold text-gray-800 mb-4">Quiz Completed!</h2>
                  <div className="text-6xl font-black text-blue-600 mb-6">{quizScore.score} / {quizScore.total}</div>
                  <button onClick={() => setActiveQuiz(null)} className="px-8 py-3 bg-slate-800 text-white rounded-xl hover:bg-slate-900 font-bold">Back to Quizzes</button>
                </div>
              ) : (
                <div className="bg-white p-8 rounded-3xl shadow-sm border border-gray-100">
                  <h2 className="text-2xl font-bold text-gray-800 mb-6">{activeQuiz.title}</h2>
                  <div className="space-y-8">
                    {activeQuiz.questions.map((q: any, qIndex: number) => (
                      <div key={qIndex} className="p-6 bg-slate-50 rounded-xl border border-gray-200">
                        <p className="font-bold text-gray-900 mb-4">{qIndex + 1}. {q.text}</p>
                        <div className="space-y-2">
                          {q.options.map((opt: string, oIndex: number) => (
                            <label key={oIndex} className="flex items-center gap-3 p-3 bg-white border border-gray-200 rounded-lg cursor-pointer hover:bg-blue-50">
                              <input 
                                type="radio" 
                                name={`q-${qIndex}`} 
                                checked={quizAnswers[qIndex] === oIndex}
                                onChange={() => {
                                  const newA = [...quizAnswers];
                                  newA[qIndex] = oIndex;
                                  setQuizAnswers(newA);
                                }}
                                className="w-4 h-4 text-blue-600"
                              />
                              <span className="text-gray-700">{opt}</span>
                            </label>
                          ))}
                        </div>
                      </div>
                    ))}
                  </div>
                  <div className="mt-8 flex gap-4">
                    <button onClick={() => setActiveQuiz(null)} className="px-6 py-3 bg-gray-200 text-gray-800 font-bold rounded-xl">Cancel</button>
                    <button onClick={submitQuiz} className="flex-1 py-3 bg-blue-600 text-white font-bold rounded-xl hover:bg-blue-700">Submit Answers</button>
                  </div>
                </div>
              )}
            </div>
          </div>
        )}

        {/* PAPERS TAB */}
        {activeTab === 'papers' && (
          <div className="flex-1 overflow-y-auto p-8 bg-slate-50">
            <div className="max-w-4xl mx-auto grid gap-6">
              {papers.length === 0 ? <p className="text-gray-500 text-center py-10">No question papers uploaded for {activeSubject} Class {studentContext.classLevel}.</p> : null}
              {papers.map((p, i) => (
                <div key={i} className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 flex flex-col gap-4">
                  <div className="flex justify-between items-center">
                    <div className="flex items-center gap-4">
                      <div className="w-12 h-12 bg-red-100 text-red-600 rounded-xl flex items-center justify-center font-bold">PDF</div>
                      <div>
                        <h3 className="font-bold text-lg text-gray-800">{p.title}</h3>
                        <p className="text-gray-500 text-sm">{p.filename}</p>
                      </div>
                    </div>
                    <div className="flex gap-2">
                      <a href={`http://localhost:8000/downloads/papers/${p.id}_${encodeURIComponent(p.filename)}`} target="_blank" rel="noreferrer" className="px-4 py-2 bg-emerald-50 text-emerald-700 font-bold rounded-lg hover:bg-emerald-100 transition-colors">
                        Read Online
                      </a>
                      <a href={`http://localhost:8000/downloads/papers/${p.id}_${encodeURIComponent(p.filename)}`} download target="_blank" rel="noreferrer" className="px-4 py-2 bg-blue-50 text-blue-700 font-bold rounded-lg hover:bg-blue-100 transition-colors">
                        Download
                      </a>
                    </div>
                  </div>
                  
                    {getPaperSubmission(p.id)?.status === 'graded' ? (
                      <div className="mt-4 pt-4 border-t border-gray-100">
                        <div className="p-4 bg-emerald-50 border border-emerald-200 rounded-xl">
                          <p className="text-emerald-800 font-bold">Marks Awarded: {getPaperSubmission(p.id)?.marks}</p>
                        </div>
                      </div>
                    ) : (
                      <div className="mt-4 pt-4 border-t border-gray-100 flex items-center gap-4">
                        <div className="flex-1">
                          <label className="block text-sm font-medium text-gray-700 mb-1">Upload Answer Sheet (PDF)</label>
                          <input 
                            type="file" 
                            accept=".pdf"
                            onChange={e => {
                              if (e.target.files && e.target.files[0]) {
                                setAnswerFiles(prev => ({...prev, [p.id]: e.target.files![0]}));
                              }
                            }}
                            className="block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100 cursor-pointer"
                          />
                        </div>
                        <button 
                          onClick={() => handleUploadAnswer(p.id)}
                          disabled={!answerFiles[p.id]}
                          className="px-6 py-2 bg-blue-600 text-white font-bold rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors mt-6"
                        >
                          Submit
                        </button>
                      </div>
                    )}
                    {uploadStatus[p.id] && (
                      <p className={`text-sm mt-2 font-medium ${uploadStatus[p.id].includes('Error') || uploadStatus[p.id].includes('Failed') ? 'text-red-500' : 'text-emerald-600'}`}>
                        {uploadStatus[p.id]}
                      </p>
                    )}
                </div>
              ))}
            </div>
          </div>
        )}

        {/* MATERIALS TAB */}
        {activeTab === 'materials' && (
          <div className="flex-1 overflow-y-auto p-8 bg-slate-50">
            <div className="max-w-4xl mx-auto grid gap-6">
              {materials.length === 0 ? <p className="text-gray-500 text-center py-10">No syllabus materials uploaded for {activeSubject} Class {studentContext.classLevel}.</p> : null}
              {materials.map((m, i) => (
                <div key={i} className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 flex justify-between items-center">
                  <div className="flex items-center gap-4">
                    <div className="w-12 h-12 bg-orange-100 text-orange-600 rounded-xl flex items-center justify-center font-bold">PDF</div>
                    <div>
                      <h3 className="font-bold text-lg text-gray-800">{m.title}</h3>
                      <p className="text-gray-500 text-sm">{m.filename}</p>
                    </div>
                  </div>
                  <a href={`http://localhost:8000/downloads/syllabus/${m.download_name}`} target="_blank" rel="noreferrer" className="px-6 py-2 bg-blue-50 text-blue-700 font-bold rounded-lg hover:bg-blue-100">
                    Read & Download
                  </a>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* History Tab */}
        {activeTab === 'history' && (
          <div className="flex-1 overflow-y-auto p-8 bg-slate-50">
            <div className="max-w-4xl mx-auto">
              <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
                <div className="p-8 border-b border-gray-100 bg-gray-50/50">
                  <h2 className="text-xl font-bold text-gray-900">My Question History</h2>
                  <p className="text-gray-500 text-sm mt-1">Review questions you've previously asked EduBOT.</p>
                </div>
                <div className="p-8 space-y-6">
                  {chatHistory.length === 0 ? <p className="text-gray-500 text-center py-8">No history found.</p> : chatHistory.map((h, i) => (
                    <div key={i} className="border border-gray-100 rounded-xl p-6 space-y-4">
                      <div className="flex justify-between items-center text-sm">
                        <span className="bg-indigo-100 text-indigo-800 px-3 py-1 rounded-full font-bold">{h.subject}</span>
                        <span className="text-gray-400 font-medium">{new Date(h.timestamp).toLocaleString()}</span>
                      </div>
                      <div>
                        <p className="font-bold text-gray-800 mb-2 flex items-start gap-2">
                          <span className="text-indigo-600">Q:</span> {h.question}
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
          </div>
        )}

        {/* Support Tab */}
        {activeTab === 'support' && (
          <div className="flex-1 overflow-y-auto p-8 bg-slate-50">
            <div className="max-w-4xl mx-auto space-y-6">
              <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
                <div className="p-8 border-b border-gray-100 bg-gray-50/50">
                  <h2 className="text-xl font-bold text-gray-900">Raise a Support Ticket</h2>
                  <p className="text-gray-500 text-sm mt-1">Send a message directly to a teacher.</p>
                </div>
                <div className="p-8">
                  <form onSubmit={handleCreateTicket} className="space-y-5">
                    <div>
                      <label className="block text-sm font-semibold text-gray-700 mb-2">To (Teacher)</label>
                      <select value={ticketTeacherId} onChange={e => setTicketTeacherId(e.target.value)} className="w-full border border-gray-200 p-3 rounded-xl outline-none focus:ring-2 focus:ring-indigo-500 bg-gray-50" required>
                        {teachers.map(t => <option key={t.id} value={t.id}>{t.name} ({t.email})</option>)}
                      </select>
                    </div>
                    <div>
                      <label className="block text-sm font-semibold text-gray-700 mb-2">Subject</label>
                      <input type="text" value={ticketSubject} onChange={e => setTicketSubject(e.target.value)} className="w-full border border-gray-200 p-3 rounded-xl outline-none focus:ring-2 focus:ring-indigo-500 bg-gray-50" required placeholder="What do you need help with?" />
                    </div>
                    <div>
                      <label className="block text-sm font-semibold text-gray-700 mb-2">Message</label>
                      <textarea value={ticketBody} onChange={e => setTicketBody(e.target.value)} className="w-full border border-gray-200 p-3 rounded-xl outline-none focus:ring-2 focus:ring-indigo-500 bg-gray-50 h-32 resize-none" required placeholder="Describe your issue..."></textarea>
                    </div>
                    <button type="submit" className="bg-indigo-600 text-white px-8 py-3 rounded-xl font-bold hover:bg-indigo-700 shadow-md">Raise Ticket</button>
                  </form>
                </div>
              </div>

              <div className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
                  {!selectedTicketId ? (
                    <>
                      <div className="p-8 border-b border-gray-100 bg-gray-50/50">
                        <h2 className="text-xl font-bold text-gray-900">My Tickets</h2>
                      </div>
                      <div className="divide-y divide-gray-100 bg-white">
                        {tickets.length === 0 ? <p className="text-gray-500 text-center py-10">No tickets found.</p> : tickets.map((t, i) => (
                          <div key={i} onClick={() => setSelectedTicketId(t.id)} className={`p-6 cursor-pointer hover:bg-gray-50 transition-colors ${t.status === 'resolved' ? 'opacity-70' : ''}`}>
                            <div className="flex justify-between items-start mb-2">
                              <div>
                                <h3 className="font-bold text-lg text-gray-900">{t.subject}</h3>
                                <p className="text-xs text-gray-500 mt-1 font-medium tracking-wide">TICKET #{t.id} &bull; TEACHER: {teachers.find(th => th.id === t.teacher_id)?.name || 'Unknown'}</p>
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
                          <button onClick={() => setSelectedTicketId(null)} className="text-sm text-indigo-600 hover:underline mb-2 font-medium flex items-center">&larr; Back to Tickets</button>
                          <h2 className="text-xl font-bold text-gray-900">{tickets.find(t => t.id === selectedTicketId)?.subject}</h2>
                          <p className="text-xs text-gray-500 mt-1 font-medium tracking-wide">TICKET #{selectedTicketId} &bull; TEACHER: {teachers.find(th => th.id === tickets.find(t => t.id === selectedTicketId)?.teacher_id)?.name || 'Unknown'}</p>
                        </div>
                        {tickets.find(t => t.id === selectedTicketId)?.status === 'open' && (
                          <button onClick={() => {handleResolveTicket(selectedTicketId); setSelectedTicketId(null);}} className="bg-emerald-100 text-emerald-800 text-xs px-4 py-2 rounded-full font-bold hover:bg-emerald-200 transition-colors shadow-sm">Mark Resolved</button>
                        )}
                      </div>
                      <div className="p-8 space-y-6 bg-gray-50">
                        <div className="space-y-4 pt-2">
                          {tickets.find(t => t.id === selectedTicketId)?.history.map((msg: any, idx: number) => (
                            <div key={idx} className={`p-4 rounded-xl text-sm ${msg.sender_role === 'student' ? 'bg-indigo-50 ml-12 border border-indigo-100' : 'bg-gray-100 mr-12 border border-gray-200'}`}>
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
                              placeholder="Type your reply..." 
                              className="flex-1 border border-gray-200 p-3 rounded-xl outline-none focus:ring-2 focus:ring-indigo-500 bg-white" 
                              onKeyDown={e => { if (e.key === 'Enter') handleReplyTicket(selectedTicketId); }}
                            />
                            <button onClick={() => handleReplyTicket(selectedTicketId)} className="bg-indigo-600 text-white px-6 py-3 rounded-xl font-bold hover:bg-indigo-700 shadow-sm">Send</button>
                          </div>
                        )}
                      </div>
                    </>
                  )}
                </div>
              </div>
            </div>
          )}
        </main>
    </div>
  );
}
