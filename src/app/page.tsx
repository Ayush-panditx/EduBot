import Link from 'next/link';

export default function Home() {
  return (
    <div className="min-h-screen bg-slate-950 flex flex-col items-center justify-center p-8 relative overflow-hidden">
      
      {/* Background Gradients */}
      <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-blue-600/30 rounded-full blur-[120px] pointer-events-none" />
      <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-purple-600/30 rounded-full blur-[120px] pointer-events-none" />
      
      <div className="max-w-5xl w-full text-center space-y-12 relative z-10">
        
        {/* Hero Section */}
        <div className="space-y-6">
          <h1 className="text-6xl md:text-7xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-purple-500 tracking-tight pb-2">
            Welcome to EduBOT
          </h1>
          <p className="text-xl md:text-2xl text-slate-400 max-w-2xl mx-auto font-light">
            The intelligent, syllabus-grounded AI assistant designed to elevate learning and streamline classroom management.
          </p>
        </div>

        {/* Portal Links */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 pt-8">
          
          {/* Admin Portal */}
          <Link href="/login?role=admin" className="group relative p-8 rounded-3xl bg-slate-900/50 border border-slate-800 backdrop-blur-xl hover:bg-slate-800/80 hover:border-slate-700 transition-all duration-300 flex flex-col items-center text-center shadow-2xl hover:-translate-y-2">
            <div className="absolute inset-0 bg-gradient-to-br from-purple-500/10 to-transparent opacity-0 group-hover:opacity-100 rounded-3xl transition-opacity duration-300" />
            <h2 className="text-2xl font-bold text-slate-100 mb-3">Admin Portal</h2>
          </Link>

          {/* Teacher Portal */}
          <Link href="/login?role=teacher" className="group relative p-8 rounded-3xl bg-slate-900/50 border border-slate-800 backdrop-blur-xl hover:bg-slate-800/80 hover:border-slate-700 transition-all duration-300 flex flex-col items-center text-center shadow-2xl hover:-translate-y-2">
            <div className="absolute inset-0 bg-gradient-to-br from-emerald-500/10 to-transparent opacity-0 group-hover:opacity-100 rounded-3xl transition-opacity duration-300" />
            <h2 className="text-2xl font-bold text-slate-100 mb-3">Teacher Portal</h2>
          </Link>

          {/* Student Portal */}
          <Link href="/login?role=student" className="group relative p-8 rounded-3xl bg-slate-900/50 border border-slate-800 backdrop-blur-xl hover:bg-slate-800/80 hover:border-slate-700 transition-all duration-300 flex flex-col items-center text-center shadow-2xl hover:-translate-y-2">
            <div className="absolute inset-0 bg-gradient-to-br from-blue-500/10 to-transparent opacity-0 group-hover:opacity-100 rounded-3xl transition-opacity duration-300" />
            <h2 className="text-2xl font-bold text-slate-100 mb-3">Student Portal</h2>
          </Link>

        </div>

      </div>
    </div>
  );
}
