import os
import base64

def get_base64_image(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            encoded = base64.b64encode(img_file.read()).decode('utf-8')
            ext = os.path.splitext(image_path)[1].lower().replace('.', '')
            if ext == 'jpg': ext = 'jpeg'
            return f"data:image/{ext};base64,{encoded}"
    return ""

# Paths to the two images
hld_path = r"c:\Important files\DATA SCIENCE & GEN AI\Projects\AI Chatbot Development\Edu-BOT\presentation\assets\project_architecture_hld.png"
details_path = r"c:\Important files\DATA SCIENCE & GEN AI\Projects\AI Chatbot Development\Edu-BOT\presentation\assets\project_statement_details.png"

hld_base64 = get_base64_image(hld_path)
details_base64 = get_base64_image(details_path)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Edu-BOT: AI-Powered Educational Assistant & LMS — Ayush Dwivedi</title>
  
  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800;900&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=Fira+Code:wght@400;500;600&display=swap" rel="stylesheet">
  
  <!-- FontAwesome Icons -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  
  <!-- Chart.js for Interactive EDA & Visualizations -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

  <style>
    :root {{
      --bg-dark: #070b14;
      --bg-card: rgba(15, 23, 42, 0.72);
      --bg-card-hover: rgba(30, 41, 59, 0.85);
      --border-card: rgba(255, 255, 255, 0.08);
      --border-highlight: rgba(99, 102, 241, 0.35);
      --primary: #6366f1;
      --primary-light: #818cf8;
      --secondary: #06b6d4;
      --accent: #ec4899;
      --success: #10b981;
      --warning: #f59e0b;
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
      --text-dim: #64748b;
      --gradient-primary: linear-gradient(135deg, #6366f1 0%, #38bdf8 100%);
      --gradient-accent: linear-gradient(135deg, #ec4899 0%, #8b5cf6 100%);
      --gradient-emerald: linear-gradient(135deg, #10b981 0%, #06b6d4 100%);
      --gradient-amber: linear-gradient(135deg, #f59e0b 0%, #ef4444 100%);
      --font-heading: 'Outfit', sans-serif;
      --font-body: 'Plus Jakarta Sans', sans-serif;
      --font-mono: 'Fira Code', monospace;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      background-color: var(--bg-dark);
      color: var(--text-main);
      font-family: var(--font-body);
      overflow: hidden;
      height: 100vh;
      width: 100vw;
      user-select: none;
      position: relative;
    }}

    /* Futuristic Dynamic Canvas & Background Overlay */
    #particle-canvas {{
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      z-index: 1;
      pointer-events: none;
      opacity: 0.6;
    }}

    .bg-grid-pattern {{
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background-image: 
        radial-gradient(circle at 15% 20%, rgba(99, 102, 241, 0.12) 0%, transparent 40%),
        radial-gradient(circle at 85% 80%, rgba(6, 182, 212, 0.1) 0%, transparent 40%),
        radial-gradient(circle at 50% 50%, rgba(139, 92, 246, 0.06) 0%, transparent 60%),
        linear-gradient(rgba(255, 255, 255, 0.02) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, 0.02) 1px, transparent 1px);
      background-size: 100% 100%, 100% 100%, 100% 100%, 48px 48px, 48px 48px;
      z-index: 2;
      pointer-events: none;
    }}

    /* Presentation Container */
    .deck-container {{
      position: relative;
      width: 100vw;
      height: 100vh;
      z-index: 5;
      overflow: hidden;
    }}

    /* Individual Slide */
    .slide {{
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      padding: 3rem 4.5rem 5rem 4.5rem;
      opacity: 0;
      visibility: hidden;
      transform: scale(0.96) translateY(20px);
      transition: opacity 0.5s cubic-bezier(0.16, 1, 0.3, 1), transform 0.5s cubic-bezier(0.16, 1, 0.3, 1), visibility 0.5s;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      scrollbar-width: thin;
      scrollbar-color: rgba(99, 102, 241, 0.4) transparent;
    }}

    .slide.active {{
      opacity: 1;
      visibility: visible;
      transform: scale(1) translateY(0);
      z-index: 10;
    }}

    .slide::-webkit-scrollbar {{
      width: 6px;
    }}
    .slide::-webkit-scrollbar-thumb {{
      background: rgba(99, 102, 241, 0.4);
      border-radius: 4px;
    }}

    /* Slide Header */
    .slide-header {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 1.8rem;
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
      padding-bottom: 0.9rem;
      flex-shrink: 0;
    }}

    .slide-title-group {{
      display: flex;
      flex-direction: column;
      gap: 0.25rem;
    }}

    .slide-tag {{
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.12em;
      color: var(--secondary);
    }}

    .slide-title {{
      font-family: var(--font-heading);
      font-size: 2.1rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      background: linear-gradient(135deg, #ffffff 30%, #cbd5e1 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }}

    .slide-badge {{
      display: flex;
      align-items: center;
      gap: 0.5rem;
      padding: 0.35rem 0.85rem;
      border-radius: 9999px;
      font-size: 0.8rem;
      font-weight: 600;
      background: rgba(99, 102, 241, 0.15);
      border: 1px solid rgba(99, 102, 241, 0.3);
      color: var(--primary-light);
    }}

    /* Slide Content Area */
    .slide-body {{
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: center;
      gap: 1.5rem;
    }}

    /* Cards & Glassmorphism */
    .glass-card {{
      background: var(--bg-card);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border: 1px solid var(--border-card);
      border-radius: 18px;
      padding: 1.5rem;
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.5);
      position: relative;
      overflow: hidden;
    }}

    .glass-card:hover {{
      border-color: var(--border-highlight);
      transform: translateY(-3px);
      box-shadow: 0 20px 35px -12px rgba(99, 102, 241, 0.15);
    }}

    .glass-card::before {{
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 3px;
      background: linear-gradient(90deg, transparent, rgba(99, 102, 241, 0.4), transparent);
    }}

    /* Grid Layouts */
    .grid-2 {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 1.5rem;
    }}

    .grid-3 {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 1.25rem;
    }}

    .grid-4 {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 1.1rem;
    }}

    .grid-1-2 {{
      display: grid;
      grid-template-columns: 1fr 1.6fr;
      gap: 1.5rem;
      align-items: center;
    }}

    .grid-2-1 {{
      display: grid;
      grid-template-columns: 1.6fr 1fr;
      gap: 1.5rem;
      align-items: center;
    }}

    /* Typography & Utilities */
    h3.card-title {{
      font-family: var(--font-heading);
      font-size: 1.2rem;
      font-weight: 700;
      margin-bottom: 0.8rem;
      display: flex;
      align-items: center;
      gap: 0.6rem;
      color: #fff;
    }}

    p.lead-text {{
      font-size: 1rem;
      line-height: 1.65;
      color: var(--text-muted);
    }}

    ul.feature-list {{
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 0.75rem;
    }}

    ul.feature-list li {{
      display: flex;
      align-items: flex-start;
      gap: 0.65rem;
      font-size: 0.92rem;
      line-height: 1.5;
      color: #cbd5e1;
    }}

    ul.feature-list li i {{
      color: var(--secondary);
      margin-top: 0.2rem;
      font-size: 0.85rem;
      flex-shrink: 0;
    }}

    .highlight-badge {{
      display: inline-block;
      padding: 0.2rem 0.6rem;
      border-radius: 6px;
      font-size: 0.78rem;
      font-weight: 600;
      background: rgba(6, 182, 212, 0.15);
      color: var(--secondary);
      border: 1px solid rgba(6, 182, 212, 0.3);
    }}

    /* Metrics & Stats Counters */
    .stat-box {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 1.2rem;
      border-radius: 14px;
      background: rgba(255, 255, 255, 0.02);
      border: 1px solid rgba(255, 255, 255, 0.05);
    }}

    .stat-number {{
      font-family: var(--font-heading);
      font-size: 2.2rem;
      font-weight: 800;
      background: var(--gradient-primary);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      line-height: 1.1;
      margin-bottom: 0.3rem;
    }}

    .stat-label {{
      font-size: 0.8rem;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      font-weight: 600;
    }}

    /* Image Display & Zoom Lightbox */
    .image-container {{
      position: relative;
      border-radius: 14px;
      overflow: hidden;
      border: 1px solid rgba(255, 255, 255, 0.12);
      background: #000;
      cursor: zoom-in;
      transition: all 0.3s ease;
      box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.7);
    }}

    .image-container:hover {{
      border-color: var(--primary-light);
      box-shadow: 0 15px 35px -5px rgba(99, 102, 241, 0.3);
    }}

    .image-container img {{
      width: 100%;
      height: auto;
      display: block;
      transition: transform 0.4s ease;
    }}

    .image-container:hover img {{
      transform: scale(1.02);
    }}

    .image-zoom-hint {{
      position: absolute;
      bottom: 12px;
      right: 12px;
      background: rgba(0, 0, 0, 0.75);
      backdrop-filter: blur(8px);
      border: 1px solid rgba(255, 255, 255, 0.2);
      padding: 0.35rem 0.75rem;
      border-radius: 8px;
      font-size: 0.75rem;
      color: #fff;
      display: flex;
      align-items: center;
      gap: 0.4rem;
      pointer-events: none;
    }}

    /* Lightbox Modal */
    .lightbox-modal {{
      position: fixed;
      top: 0;
      left: 0;
      width: 100vw;
      height: 100vh;
      background: rgba(3, 7, 18, 0.95);
      backdrop-filter: blur(20px);
      z-index: 1000;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 2rem;
      opacity: 0;
      transition: opacity 0.3s ease;
    }}

    .lightbox-modal.active {{
      display: flex;
      opacity: 1;
    }}

    .lightbox-content {{
      max-width: 95vw;
      max-height: 90vh;
      object-fit: contain;
      border-radius: 12px;
      box-shadow: 0 25px 60px -15px rgba(0, 0, 0, 0.9);
      border: 1px solid rgba(255, 255, 255, 0.2);
    }}

    .lightbox-close {{
      position: absolute;
      top: 24px;
      right: 32px;
      color: #fff;
      font-size: 2rem;
      cursor: pointer;
      background: rgba(255, 255, 255, 0.1);
      width: 48px;
      height: 48px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: background 0.2s;
    }}

    .lightbox-close:hover {{
      background: rgba(239, 68, 68, 0.6);
    }}

    /* Interactive Table of Contents Grid */
    .toc-card {{
      background: rgba(15, 23, 42, 0.65);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 14px;
      padding: 1.1rem 1.25rem;
      display: flex;
      align-items: center;
      gap: 1rem;
      cursor: pointer;
      transition: all 0.25s ease;
      text-decoration: none;
      color: inherit;
    }}

    .toc-card:hover {{
      background: rgba(30, 41, 59, 0.85);
      border-color: var(--primary);
      transform: translateX(6px);
    }}

    .toc-num {{
      font-family: var(--font-mono);
      font-size: 0.9rem;
      font-weight: 700;
      width: 32px;
      height: 32px;
      border-radius: 8px;
      background: rgba(99, 102, 241, 0.15);
      color: var(--primary-light);
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}

    .toc-info {{
      display: flex;
      flex-direction: column;
    }}

    .toc-title {{
      font-size: 0.95rem;
      font-weight: 600;
      color: #f1f5f9;
    }}

    .toc-desc {{
      font-size: 0.75rem;
      color: var(--text-dim);
    }}

    /* Table Styling for Data Dictionary & Validation */
    .styled-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.86rem;
      text-align: left;
    }}

    .styled-table thead tr {{
      background: rgba(99, 102, 241, 0.12);
      border-bottom: 2px solid rgba(99, 102, 241, 0.3);
    }}

    .styled-table th {{
      padding: 0.75rem 1rem;
      font-weight: 600;
      color: var(--secondary);
      text-transform: uppercase;
      font-size: 0.74rem;
      letter-spacing: 0.05em;
    }}

    .styled-table td {{
      padding: 0.75rem 1rem;
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
      color: #cbd5e1;
    }}

    .styled-table tbody tr:hover {{
      background: rgba(255, 255, 255, 0.03);
    }}

    /* Interactive Role Switcher Tabs (Slide 12) */
    .role-tabs {{
      display: flex;
      gap: 0.8rem;
      margin-bottom: 1.2rem;
    }}

    .role-tab {{
      padding: 0.6rem 1.4rem;
      border-radius: 12px;
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.08);
      color: var(--text-muted);
      cursor: pointer;
      font-weight: 600;
      font-size: 0.9rem;
      display: flex;
      align-items: center;
      gap: 0.6rem;
      transition: all 0.25s;
    }}

    .role-tab.active {{
      background: rgba(99, 102, 241, 0.2);
      border-color: var(--primary);
      color: #fff;
      box-shadow: 0 4px 15px rgba(99, 102, 241, 0.25);
    }}

    .role-panel {{
      display: none;
    }}

    .role-panel.active {{
      display: block;
      animation: fadeIn 0.4s ease;
    }}

    @keyframes fadeIn {{
      from {{ opacity: 0; transform: translateY(8px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}

    /* Bottom Control Bar */
    .bottom-bar {{
      position: fixed;
      bottom: 0;
      left: 0;
      width: 100%;
      height: 60px;
      background: rgba(10, 15, 29, 0.88);
      backdrop-filter: blur(16px);
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      z-index: 100;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 2.5rem;
    }}

    .progress-track {{
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 3px;
      background: rgba(255, 255, 255, 0.08);
    }}

    .progress-fill {{
      height: 100%;
      width: 0%;
      background: var(--gradient-primary);
      transition: width 0.3s ease;
    }}

    .bar-left {{
      display: flex;
      align-items: center;
      gap: 1rem;
    }}

    .author-badge {{
      display: flex;
      align-items: center;
      gap: 0.6rem;
      font-size: 0.85rem;
    }}

    .author-avatar {{
      width: 32px;
      height: 32px;
      border-radius: 50%;
      background: var(--gradient-primary);
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 700;
      font-size: 0.8rem;
      color: #fff;
    }}

    .bar-center {{
      display: flex;
      align-items: center;
      gap: 1.2rem;
    }}

    .nav-btn {{
      background: rgba(255, 255, 255, 0.06);
      border: 1px solid rgba(255, 255, 255, 0.1);
      color: #fff;
      width: 38px;
      height: 38px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.2s;
    }}

    .nav-btn:hover {{
      background: rgba(99, 102, 241, 0.3);
      border-color: var(--primary);
    }}

    .slide-counter {{
      font-family: var(--font-mono);
      font-size: 0.9rem;
      color: var(--text-muted);
      font-weight: 600;
    }}

    .bar-right {{
      display: flex;
      align-items: center;
      gap: 0.8rem;
    }}

    .action-btn {{
      background: transparent;
      border: 1px solid rgba(255, 255, 255, 0.1);
      color: var(--text-muted);
      padding: 0.4rem 0.8rem;
      border-radius: 8px;
      font-size: 0.8rem;
      display: flex;
      align-items: center;
      gap: 0.4rem;
      cursor: pointer;
      transition: all 0.2s;
    }}

    .action-btn:hover {{
      background: rgba(255, 255, 255, 0.08);
      color: #fff;
    }}

    /* Overview Grid Modal */
    .overview-modal {{
      position: fixed;
      top: 0;
      left: 0;
      width: 100vw;
      height: 100vh;
      background: rgba(5, 10, 20, 0.94);
      backdrop-filter: blur(25px);
      z-index: 500;
      display: none;
      padding: 3rem;
      overflow-y: auto;
    }}

    .overview-modal.active {{
      display: block;
    }}

    .overview-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
      gap: 1.5rem;
      max-width: 1300px;
      margin: 0 auto;
      padding-bottom: 3rem;
    }}

    .overview-item {{
      background: rgba(15, 23, 42, 0.8);
      border: 1px solid rgba(255, 255, 255, 0.1);
      border-radius: 12px;
      padding: 1.2rem;
      cursor: pointer;
      transition: all 0.2s;
      position: relative;
    }}

    .overview-item:hover, .overview-item.current {{
      border-color: var(--primary);
      transform: translateY(-4px);
      box-shadow: 0 10px 25px rgba(99, 102, 241, 0.25);
    }}

    .overview-item.current {{
      background: rgba(99, 102, 241, 0.15);
    }}

    /* Title Slide Custom Styling */
    .title-hero {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      height: 80vh;
      gap: 1.5rem;
    }}

    .title-badge-top {{
      display: inline-flex;
      align-items: center;
      gap: 0.6rem;
      padding: 0.45rem 1.2rem;
      border-radius: 9999px;
      background: rgba(99, 102, 241, 0.12);
      border: 1px solid rgba(99, 102, 241, 0.3);
      color: var(--primary-light);
      font-size: 0.9rem;
      font-weight: 600;
      letter-spacing: 0.05em;
    }}

    .main-title {{
      font-family: var(--font-heading);
      font-size: 3.8rem;
      font-weight: 900;
      line-height: 1.1;
      letter-spacing: -0.03em;
      background: linear-gradient(135deg, #ffffff 20%, #93c5fd 60%, #c084fc 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      max-width: 950px;
    }}

    .main-subtitle {{
      font-size: 1.3rem;
      color: var(--text-muted);
      max-width: 750px;
      line-height: 1.6;
      font-weight: 400;
    }}

    .presenter-card {{
      margin-top: 1.5rem;
      display: flex;
      align-items: center;
      gap: 1.5rem;
      background: rgba(15, 23, 42, 0.85);
      border: 1px solid rgba(99, 102, 241, 0.3);
      border-radius: 20px;
      padding: 1.1rem 2.2rem;
      box-shadow: 0 15px 40px -10px rgba(0, 0, 0, 0.6);
    }}

    .presenter-avatar-large {{
      width: 60px;
      height: 60px;
      border-radius: 50%;
      background: var(--gradient-primary);
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: var(--font-heading);
      font-size: 1.5rem;
      font-weight: 800;
      color: #fff;
      box-shadow: 0 0 25px rgba(99, 102, 241, 0.5);
    }}

    .presenter-details {{
      text-align: left;
    }}

    .presenter-name {{
      font-family: var(--font-heading);
      font-size: 1.45rem;
      font-weight: 800;
      color: #fff;
    }}

    .presenter-title {{
      font-size: 1rem;
      font-weight: 600;
      color: var(--secondary);
      letter-spacing: 0.04em;
    }}

    .start-btn {{
      margin-top: 1rem;
      padding: 0.85rem 2.2rem;
      background: var(--gradient-primary);
      color: #fff;
      border: none;
      border-radius: 12px;
      font-family: var(--font-heading);
      font-size: 1.05rem;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 0.8rem;
      transition: all 0.3s;
      box-shadow: 0 10px 25px rgba(99, 102, 241, 0.4);
    }}

    .start-btn:hover {{
      transform: translateY(-2px);
      box-shadow: 0 15px 35px rgba(99, 102, 241, 0.6);
    }}

    /* Print View Styling */
    @media print {{
      body {{
        overflow: visible !important;
        height: auto !important;
        background: #0f172a !important;
      }}
      .slide {{
        position: relative !important;
        page-break-after: always !important;
        opacity: 1 !important;
        visibility: visible !important;
        transform: none !important;
        height: 100vh !important;
      }}
      .bottom-bar, #particle-canvas, .lightbox-modal, .overview-modal {{
        display: none !important;
      }}
    }}
  </style>
</head>
<body>

  <!-- Floating Ambient Particles Canvas -->
  <canvas id="particle-canvas"></canvas>
  <div class="bg-grid-pattern"></div>

  <!-- Main Presentation Slides Deck -->
  <div class="deck-container" id="deck">

    <!-- ==================== SLIDE 0: TITLE SLIDE ==================== -->
    <section class="slide active" id="slide-0">
      <div class="title-hero">
        <div class="title-badge-top">
          <i class="fa-solid fa-graduation-cap"></i> Academic Learning & Student Support • CRISP-ML(Q)
        </div>
        
        <h1 class="main-title">Edu-BOT: AI-Powered Educational Assistant & LMS</h1>
        
        <p class="main-subtitle">
          A Syllabus-Constrained Retrieval-Augmented Generation (RAG) Platform & Multi-Tenant Learning Management Ecosystem for K-12 Education
        </p>

        <div class="presenter-card">
          <div class="presenter-avatar-large">AD</div>
          <div class="presenter-details">
            <div class="presenter-name">Ayush Dwivedi</div>
            <div class="presenter-title"><i class="fa-solid fa-brain"></i> Data Scientist</div>
            <div style="font-size: 0.82rem; color: var(--text-dim); margin-top: 0.2rem;">Artificial Intelligence & Education Technology</div>
          </div>
        </div>

        <button class="start-btn" onclick="goToSlide(1)">
          <span>Explore Project</span>
          <i class="fa-solid fa-arrow-right"></i>
        </button>
      </div>
    </section>


    <!-- ==================== SLIDE 1: CONTENTS ==================== -->
    <section class="slide" id="slide-1">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-list-check"></i> Project Roadmap</span>
          <h2 class="slide-title">Table of Contents & Executive Agenda</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-layer-group"></i> 13 Core Modules</div>
      </div>

      <div class="slide-body">
        <div class="grid-3" style="grid-template-columns: repeat(3, 1fr); gap: 1rem;">
          <div class="toc-card" onclick="goToSlide(2)">
            <div class="toc-num">01</div>
            <div class="toc-info">
              <div class="toc-title">Business Problem</div>
              <div class="toc-desc">Educational gaps & classroom constraints</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(3)">
            <div class="toc-num">02</div>
            <div class="toc-info">
              <div class="toc-title">Objectives & Constraints</div>
              <div class="toc-desc">Maximize engagement, minimize off-topic</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(4)">
            <div class="toc-num">03</div>
            <div class="toc-info">
              <div class="toc-title">Project Overview & Scope</div>
              <div class="toc-desc">In-scope deliverables & K-12 boundaries</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(5)">
            <div class="toc-num">04</div>
            <div class="toc-info">
              <div class="toc-title">Project Architecture (HLD)</div>
              <div class="toc-desc">5-tier high-level system design</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(6)">
            <div class="toc-num">05</div>
            <div class="toc-info">
              <div class="toc-title">Data Collection</div>
              <div class="toc-desc">Curriculum textbooks (Classes 6-8) & DVC</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(7)">
            <div class="toc-num">06</div>
            <div class="toc-info">
              <div class="toc-title">Data Dictionary</div>
              <div class="toc-desc">Vector metadata & transactional schemas</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(8)">
            <div class="toc-num">07</div>
            <div class="toc-info">
              <div class="toc-title">Data Preprocessing</div>
              <div class="toc-desc">PyPDF extraction, cleaning & chunking</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(9)">
            <div class="toc-num">08</div>
            <div class="toc-info">
              <div class="toc-title">Exploratory Data Analysis</div>
              <div class="toc-desc">Token lengths, vocabulary & text density</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(10)">
            <div class="toc-num">09</div>
            <div class="toc-info">
              <div class="toc-title">Data Visualisation</div>
              <div class="toc-desc">Interactive distributions & latency metrics</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(11)">
            <div class="toc-num">10</div>
            <div class="toc-info">
              <div class="toc-title">Model Building & Retrieval</div>
              <div class="toc-desc">MiniLM-L6-v2 + ChromaDB + Gemini Chain</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(12)">
            <div class="toc-num">11</div>
            <div class="toc-info">
              <div class="toc-title">Application Workflow by Role</div>
              <div class="toc-desc">Student, Teacher & Admin end-to-end flows</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(13)">
            <div class="toc-num">12</div>
            <div class="toc-info">
              <div class="toc-title">Containerization & DevOps</div>
              <div class="toc-desc">Docker Compose, Prometheus & Grafana</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(14)">
            <div class="toc-num">13</div>
            <div class="toc-info">
              <div class="toc-title">Validation Performed</div>
              <div class="toc-desc">Groundedness, precision & stress tests</div>
            </div>
          </div>

          <div class="toc-card" onclick="goToSlide(15)">
            <div class="toc-num">14</div>
            <div class="toc-info">
              <div class="toc-title">Conclusion & Next Steps</div>
              <div class="toc-desc">Project impact & future roadmap</div>
            </div>
          </div>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 2: BUSINESS PROBLEM ==================== -->
    <section class="slide" id="slide-2">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-triangle-exclamation"></i> Problem Definition</span>
          <h2 class="slide-title">Business Problem</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-school"></i> K-12 Learning Obstacles</div>
      </div>

      <div class="slide-body">
        <div class="grid-1-2">
          <!-- Left: User Uploaded Project Statement Image -->
          <div class="glass-card" style="padding: 1rem;">
            <div class="image-container" onclick="openLightbox('{details_base64}')">
              <img src="{details_base64}" alt="Project Statement Details">
              <div class="image-zoom-hint"><i class="fa-solid fa-magnifying-glass-plus"></i> Click to Zoom</div>
            </div>
            <div style="font-size: 0.78rem; color: var(--text-dim); text-align: center; margin-top: 0.6rem;">
              Original Project Charter & Problem Statement Specification
            </div>
          </div>

          <!-- Right: Deep Analytical Breakdown -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #38bdf8;">
              <i class="fa-solid fa-chalkboard-user"></i> The Educational Delivery Gap
            </h3>
            <p class="lead-text" style="margin-bottom: 1.2rem;">
              Traditional classroom structures operate under fixed schedules and uniform paces, leaving diverse learners without timely, individualized attention outside school hours.
            </p>

            <div class="grid-2" style="gap: 1rem;">
              <div style="background: rgba(255,255,255,0.02); padding: 1rem; border-radius: 12px; border-left: 3px solid #ec4899;">
                <h4 style="font-size: 0.95rem; color: #fff; margin-bottom: 0.4rem;"><i class="fa-solid fa-user-slash" style="color:#ec4899;"></i> Student Disengagement</h4>
                <p style="font-size: 0.85rem; color: var(--text-muted); line-height: 1.45;">
                  Students encounter complex conceptual blocks (especially in STEM and grammar). Unresolved doubts snowball into loss of academic interest and lower retention.
                </p>
              </div>

              <div style="background: rgba(255,255,255,0.02); padding: 1rem; border-radius: 12px; border-left: 3px solid #f59e0b;">
                <h4 style="font-size: 0.95rem; color: #fff; margin-bottom: 0.4rem;"><i class="fa-solid fa-clock-rotate-left" style="color:#f59e0b;"></i> Overburdened Educators</h4>
                <p style="font-size: 0.85rem; color: var(--text-muted); line-height: 1.45;">
                  Teachers spend up to 40% of their working hours addressing repetitive baseline queries and grading basic quizzes rather than delivering targeted mentoring.
                </p>
              </div>

              <div style="background: rgba(255,255,255,0.02); padding: 1rem; border-radius: 12px; border-left: 3px solid #10b981;">
                <h4 style="font-size: 0.95rem; color: #fff; margin-bottom: 0.4rem;"><i class="fa-solid fa-shield-halved" style="color:#10b981;"></i> The Generic AI Risk</h4>
                <p style="font-size: 0.85rem; color: var(--text-muted); line-height: 1.45;">
                  Public LLMs (ChatGPT, Claude) hallucinate, deliver out-of-syllabus college-level explanations, or expose minors to uncurated external web content.
                </p>
              </div>

              <div style="background: rgba(255,255,255,0.02); padding: 1rem; border-radius: 12px; border-left: 3px solid #6366f1;">
                <h4 style="font-size: 0.95rem; color: #fff; margin-bottom: 0.4rem;"><i class="fa-solid fa-book-bookmark" style="color:#6366f1;"></i> Required Solution</h4>
                <p style="font-size: 0.85rem; color: var(--text-muted); line-height: 1.45;">
                  An AI assistant strictly grounded within the verified syllabus (NCERT Classes 6–8) delivering instant explanations and assessment workflows within school budgets.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 3: BUSINESS OBJECTIVES & CONSTRAINTS ==================== -->
    <section class="slide" id="slide-3">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-bullseye"></i> Strategic Alignment</span>
          <h2 class="slide-title">Business Objectives & Constraints</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-chart-line"></i> CRISP-ML Framework</div>
      </div>

      <div class="slide-body">
        <div class="grid-2">
          <!-- Primary Objective Card -->
          <div class="glass-card" style="border-top: 3px solid var(--secondary);">
            <h3 class="card-title" style="color: var(--secondary);">
              <i class="fa-solid fa-arrow-trend-up"></i> Primary Business Objective
            </h3>
            <div style="background: rgba(6, 182, 212, 0.08); padding: 1.2rem; border-radius: 12px; margin-bottom: 1.2rem;">
              <p style="font-size: 1.15rem; font-weight: 700; color: #fff; line-height: 1.4;">
                "Maximize student engagement and learning efficiency through 24/7 syllabus-aligned personalized academic support."
              </p>
            </div>
            <ul class="feature-list">
              <li><i class="fa-solid fa-circle-check"></i> Provide real-time, step-by-step doubt resolution across 6 subjects.</li>
              <li><i class="fa-solid fa-circle-check"></i> Reinforce learning with immediate MCQ quizzes and descriptive assessments.</li>
              <li><i class="fa-solid fa-circle-check"></i> Democratize access to quality educational support regardless of socioeconomic background.</li>
            </ul>
          </div>

          <!-- Primary Constraint Card -->
          <div class="glass-card" style="border-top: 3px solid var(--accent);">
            <h3 class="card-title" style="color: var(--accent);">
              <i class="fa-solid fa-ban"></i> Primary Business Constraint
            </h3>
            <div style="background: rgba(236, 72, 153, 0.08); padding: 1.2rem; border-radius: 12px; margin-bottom: 1.2rem;">
              <p style="font-size: 1.15rem; font-weight: 700; color: #fff; line-height: 1.4;">
                "Minimize off-topic responses by strictly restricting chatbot queries to the approved curriculum syllabus."
              </p>
            </div>
            <ul class="feature-list">
              <li><i class="fa-solid fa-triangle-exclamation" style="color: var(--accent);"></i> Zero tolerance for non-syllabus queries (e.g. pop culture, politics, gaming, college-level math).</li>
              <li><i class="fa-solid fa-triangle-exclamation" style="color: var(--accent);"></i> Politely decline off-topic prompts and steer student focus back to textbook concepts.</li>
              <li><i class="fa-solid fa-triangle-exclamation" style="color: var(--accent);"></i> Strict privacy standards for minors (no external tracking, no PII leakage).</li>
            </ul>
          </div>
        </div>

        <!-- Success Criteria Grid -->
        <div class="grid-2">
          <div class="glass-card" style="padding: 1.2rem;">
            <h4 style="color: #10b981; font-size: 1rem; margin-bottom: 0.6rem; display: flex; align-items: center; gap: 0.5rem;">
              <i class="fa-solid fa-trophy"></i> Business Success Criteria
            </h4>
            <ul class="feature-list" style="font-size: 0.85rem;">
              <li><i class="fa-solid fa-check" style="color:#10b981;"></i> <strong>Engagement Surge:</strong> Increase average student weekly active learning time by &gt;35%.</li>
              <li><i class="fa-solid fa-check" style="color:#10b981;"></i> <strong>Academic Lift:</strong> 15-20% average score improvements in standardized term evaluations.</li>
            </ul>
          </div>

          <div class="glass-card" style="padding: 1.2rem;">
            <h4 style="color: #f59e0b; font-size: 1rem; margin-bottom: 0.6rem; display: flex; align-items: center; gap: 0.5rem;">
              <i class="fa-solid fa-coins"></i> Economic Success Criteria
            </h4>
            <ul class="feature-list" style="font-size: 0.85rem;">
              <li><i class="fa-solid fa-check" style="color:#f59e0b;"></i> <strong>Low-Cost Infrastructure:</strong> Local vector embedding (MiniLM) running on standard commodity hardware without cloud GPU expenses.</li>
              <li><i class="fa-solid fa-check" style="color:#f59e0b;"></i> <strong>Sustainable Model:</strong> Operable within standard public/private school IT budgets using cost-efficient Gemini Flash API.</li>
            </ul>
          </div>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 4: PROJECT OVERVIEW & SCOPE ==================== -->
    <section class="slide" id="slide-4">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-compass"></i> Boundary Definition</span>
          <h2 class="slide-title">Project Overview and Scope</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-crosshairs"></i> Scope Management</div>
      </div>

      <div class="slide-body">
        <div class="grid-2">
          <!-- In Scope -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #10b981;">
              <i class="fa-solid fa-circle-check"></i> Project In-Scope (Phase 1 Deliverables)
            </h3>
            <ul class="feature-list">
              <li>
                <i class="fa-solid fa-check-double"></i>
                <div>
                  <strong>Curriculum Coverage:</strong> Textbooks and syllabi for Classes 6, 7, and 8 across 6 primary subjects (Science, Mathematics, Social Science, English, Hindi, Sanskrit).
                </div>
              </li>
              <li>
                <i class="fa-solid fa-check-double"></i>
                <div>
                  <strong>Role-Based Multi-Portal Architecture:</strong> Independent, secured interfaces for <strong>Students</strong> (doubts & quizzes), <strong>Teachers</strong> (quiz management, grading & audit), and <strong>Admins</strong> (user CRUD & syllabus indexing).
                </div>
              </li>
              <li>
                <i class="fa-solid fa-check-double"></i>
                <div>
                  <strong>Comprehensive Examination Lifecycle:</strong> Instant automated MCQ quiz grading + descriptive exam question paper downloads with handwritten PDF upload & teacher review.
                </div>
              </li>
              <li>
                <i class="fa-solid fa-check-double"></i>
                <div>
                  <strong>Syllabus-Grounding Guardrails:</strong> High-precision semantic retrieval with confidence thresholds ensuring questions outside the textbook are politely rejected.
                </div>
              </li>
              <li>
                <i class="fa-solid fa-check-double"></i>
                <div>
                  <strong>Telemetry & Observability:</strong> Full integration with Prometheus metrics and Grafana visual dashboards for query latency, error rates, and traffic monitoring.
                </div>
              </li>
            </ul>
          </div>

          <!-- Out of Scope -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #ef4444;">
              <i class="fa-solid fa-circle-xmark"></i> Deliverables Out of Scope
            </h3>
            <ul class="feature-list">
              <li>
                <i class="fa-solid fa-ban" style="color: #ef4444;"></i>
                <div>
                  <strong>Unrestricted Open-Web Answering:</strong> Edu-BOT does not browse Wikipedia or live web sources to prevent hallucination and maintain strict pedagogical focus.
                </div>
              </li>
              <li>
                <i class="fa-solid fa-ban" style="color: #ef4444;"></i>
                <div>
                  <strong>Native Mobile Store Apps:</strong> iOS/Android app store packages (Phase 1 leverages responsive modern Progressive Web App accessible on any smartphone browser).
                </div>
              </li>
              <li>
                <i class="fa-solid fa-ban" style="color: #ef4444;"></i>
                <div>
                  <strong>Autonomous Subjective Grading:</strong> Fully automatic grading of handwritten descriptive answers is excluded to prevent algorithmic bias; teachers retain final grading authority.
                </div>
              </li>
              <li>
                <i class="fa-solid fa-ban" style="color: #ef4444;"></i>
                <div>
                  <strong>Senior Secondary Curricula (Classes 9–12):</strong> Reserved for Phase 2 expansion once primary baseline metrics are established.
                </div>
              </li>
            </ul>
          </div>
        </div>

        <!-- Project Milestone Timeline -->
        <div class="glass-card" style="padding: 1rem 1.5rem;">
          <div style="display: flex; justify-content: space-between; align-items: center;">
            <div style="display: flex; align-items: center; gap: 0.8rem;">
              <i class="fa-solid fa-calendar-check" style="color: var(--secondary); font-size: 1.2rem;"></i>
              <span style="font-weight: 700; color: #fff; font-size: 0.95rem;">CRISP-ML Sprint Roadmap:</span>
            </div>
            <div style="display: flex; gap: 1.5rem; font-size: 0.85rem;">
              <span style="color: var(--text-muted);"><strong style="color: #fff;">Sprint 1:</strong> Architecture & Data Prep</span>
              <span style="color: var(--text-muted);"><strong style="color: #fff;">Sprint 2:</strong> RAG Pipeline & Multi-Portal Development</span>
              <span style="color: var(--text-muted);"><strong style="color: #fff;">Sprint 3:</strong> Dockerization, Observability & Validation</span>
            </div>
          </div>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 5: PROJECT ARCHITECTURE ==================== -->
    <section class="slide" id="slide-5">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-sitemap"></i> System Engineering</span>
          <h2 class="slide-title">Project Architecture (High-Level Design)</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-diagram-project"></i> 5-Tier HLD</div>
      </div>

      <div class="slide-body">
        <div class="grid-2-1">
          <!-- Left: High Resolution HLD Image -->
          <div class="glass-card" style="padding: 0.8rem;">
            <div class="image-container" onclick="openLightbox('{hld_base64}')">
              <img src="{hld_base64}" alt="High-Level Design Architecture Diagram">
              <div class="image-zoom-hint"><i class="fa-solid fa-magnifying-glass-plus"></i> Click to Zoom Fullscreen</div>
            </div>
            <div style="font-size: 0.78rem; color: var(--text-dim); text-align: center; margin-top: 0.5rem;">
              AI Chatbot for Student Learning — High Level Design (HLD) Architecture
            </div>
          </div>

          <!-- Right: Structural Architectural Tiers -->
          <div style="display: flex; flex-direction: column; gap: 0.8rem;">
            <div class="glass-card" style="padding: 0.9rem 1.1rem;">
              <h4 style="font-size: 0.9rem; color: #38bdf8; margin-bottom: 0.3rem;"><i class="fa-solid fa-users"></i> 1. User & Channels Layer</h4>
              <p style="font-size: 0.8rem; color: var(--text-muted); line-height: 1.4;">
                Next.js 16 (React 19, Tailwind) responsive web portals with role-based routing for Students, Teachers, and Administrators.
              </p>
            </div>

            <div class="glass-card" style="padding: 0.9rem 1.1rem;">
              <h4 style="font-size: 0.9rem; color: #818cf8; margin-bottom: 0.3rem;"><i class="fa-solid fa-shield-virus"></i> 2. Orchestration Layer</h4>
              <p style="font-size: 0.8rem; color: var(--text-muted); line-height: 1.4;">
                FastAPI REST Gateway managing JWT Auth, rate-limiting, session state, query intent routing, and strict syllabus guardrails.
              </p>
            </div>

            <div class="glass-card" style="padding: 0.9rem 1.1rem;">
              <h4 style="font-size: 0.9rem; color: #c084fc; margin-bottom: 0.3rem;"><i class="fa-solid fa-database"></i> 3. Knowledge & Content Layer</h4>
              <p style="font-size: 0.8rem; color: var(--text-muted); line-height: 1.4;">
                ChromaDB vector store with SentenceTransformers (<code>all-MiniLM-L6-v2</code>) + MongoDB for users, quizzes, and submissions.
              </p>
            </div>

            <div class="glass-card" style="padding: 0.9rem 1.1rem;">
              <h4 style="font-size: 0.9rem; color: #ec4899; margin-bottom: 0.3rem;"><i class="fa-solid fa-brain"></i> 4. AI Pipeline (RAG Engine)</h4>
              <p style="font-size: 0.8rem; color: var(--text-muted); line-height: 1.4;">
                Semantic top-k vector retrieval + Resilient Google Gemini Flash generation chain with automated exponential backoff fallbacks.
              </p>
            </div>

            <div class="glass-card" style="padding: 0.9rem 1.1rem;">
              <h4 style="font-size: 0.9rem; color: #10b981; margin-bottom: 0.3rem;"><i class="fa-solid fa-chart-line"></i> 5. Monitoring & Feedback Layer</h4>
              <p style="font-size: 0.8rem; color: var(--text-muted); line-height: 1.4;">
                Prometheus metrics scraping (latency, status codes, query volumes) with pre-configured Grafana analytics dashboards.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 6: DATA COLLECTION ==================== -->
    <section class="slide" id="slide-6">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-folder-open"></i> Data Ingestion</span>
          <h2 class="slide-title">Data Collection</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-book-open"></i> NCERT Curriculum Repository</div>
      </div>

      <div class="slide-body">
        <div class="grid-3">
          <div class="glass-card">
            <h3 class="card-title" style="color: #38bdf8;">
              <i class="fa-solid fa-file-pdf"></i> Textbook Ingestion
            </h3>
            <p class="lead-text" style="font-size: 0.88rem; margin-bottom: 0.8rem;">
              Official curriculum textbooks across Classes 6, 7, and 8 covering complete standard academic syllabi:
            </p>
            <ul class="feature-list" style="font-size: 0.84rem;">
              <li><i class="fa-solid fa-microscope" style="color:#38bdf8;"></i> <strong>Science:</strong> Physics, Chemistry, Biology concepts.</li>
              <li><i class="fa-solid fa-calculator" style="color:#38bdf8;"></i> <strong>Mathematics:</strong> Arithmetic, Algebra, Geometry.</li>
              <li><i class="fa-solid fa-earth-americas" style="color:#38bdf8;"></i> <strong>Social Science:</strong> History, Civics, Geography.</li>
              <li><i class="fa-solid fa-language" style="color:#38bdf8;"></i> <strong>Languages:</strong> English, Hindi, and Sanskrit literature.</li>
            </ul>
          </div>

          <div class="glass-card">
            <h3 class="card-title" style="color: #818cf8;">
              <i class="fa-solid fa-cubes-stacked"></i> Volume & Characteristics
            </h3>
            <div class="stat-box" style="margin-bottom: 0.8rem; background: rgba(99, 102, 241, 0.1);">
              <div class="stat-number">18</div>
              <div class="stat-label">Full Textbook PDFs</div>
            </div>
            <ul class="feature-list" style="font-size: 0.84rem;">
              <li><i class="fa-solid fa-check" style="color:#818cf8;"></i> <strong>3,200+</strong> Total textbook pages parsed and indexed.</li>
              <li><i class="fa-solid fa-check" style="color:#818cf8;"></i> <strong>Multilingual:</strong> Latin (English) & Devanagari (Hindi, Sanskrit).</li>
              <li><i class="fa-solid fa-check" style="color:#818cf8;"></i> <strong>Rich Elements:</strong> Mathematical expressions, diagrams, exercises.</li>
            </ul>
          </div>

          <div class="glass-card">
            <h3 class="card-title" style="color: #10b981;">
              <i class="fa-solid fa-code-branch"></i> Data Version Control (DVC)
            </h3>
            <p class="lead-text" style="font-size: 0.88rem; margin-bottom: 0.8rem;">
              Enterprise-grade version control applied to large binary assets:
            </p>
            <ul class="feature-list" style="font-size: 0.84rem;">
              <li><i class="fa-solid fa-shield" style="color:#10b981;"></i> <strong>Decoupled Git Repo:</strong> PDF binaries and ChromaDB SQLite vector indexes tracked via <code>.dvc</code> pointers.</li>
              <li><i class="fa-solid fa-repeat" style="color:#10b981;"></i> <strong>Reproducibility:</strong> Exact dataset checkpoints preserved for consistent model re-indexing.</li>
              <li><i class="fa-solid fa-arrows-rotate" style="color:#10b981;"></i> <strong>Admin Ingestion:</strong> Dynamically upload and synchronize new editions via the UI.</li>
            </ul>
          </div>
        </div>

        <!-- Ingestion Pipeline Strip -->
        <div class="glass-card" style="padding: 1rem 1.5rem; background: rgba(15, 23, 42, 0.9);">
          <div style="display: flex; justify-content: space-around; align-items: center; text-align: center;">
            <div>
              <i class="fa-solid fa-cloud-arrow-up" style="color: #38bdf8; font-size: 1.4rem; margin-bottom: 0.3rem;"></i>
              <div style="font-size: 0.8rem; font-weight: 700; color: #fff;">1. Admin Upload</div>
              <div style="font-size: 0.72rem; color: var(--text-dim);">PDFs to /backend/uploads</div>
            </div>
            <i class="fa-solid fa-chevron-right" style="color: var(--text-dim);"></i>
            <div>
              <i class="fa-solid fa-fingerprint" style="color: #818cf8; font-size: 1.4rem; margin-bottom: 0.3rem;"></i>
              <div style="font-size: 0.8rem; font-weight: 700; color: #fff;">2. Hash & Integrity</div>
              <div style="font-size: 0.72rem; color: var(--text-dim);">DVC metadata tracking</div>
            </div>
            <i class="fa-solid fa-chevron-right" style="color: var(--text-dim);"></i>
            <div>
              <i class="fa-solid fa-tags" style="color: #c084fc; font-size: 1.4rem; margin-bottom: 0.3rem;"></i>
              <div style="font-size: 0.8rem; font-weight: 700; color: #fff;">3. Metadata Binding</div>
              <div style="font-size: 0.72rem; color: var(--text-dim);">Class, Subject, Chapter</div>
            </div>
            <i class="fa-solid fa-chevron-right" style="color: var(--text-dim);"></i>
            <div>
              <i class="fa-solid fa-database" style="color: #10b981; font-size: 1.4rem; margin-bottom: 0.3rem;"></i>
              <div style="font-size: 0.8rem; font-weight: 700; color: #fff;">4. ChromaDB Ingestion</div>
              <div style="font-size: 0.72rem; color: var(--text-dim);">Class/Subject vector collections</div>
            </div>
          </div>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 7: DATA DICTIONARY ==================== -->
    <section class="slide" id="slide-7">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-table-cells"></i> Data Schema</span>
          <h2 class="slide-title">Data Dictionary</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-code"></i> Entity Specifications</div>
      </div>

      <div class="slide-body">
        <div class="grid-2">
          <!-- Table 1: Study Material & Vector Chunk Schema -->
          <div class="glass-card" style="padding: 1.2rem;">
            <h3 class="card-title" style="color: #38bdf8; font-size: 1.05rem;">
              <i class="fa-solid fa-vector-square"></i> Vector Store & Textbook Schema (ChromaDB)
            </h3>
            <table class="styled-table">
              <thead>
                <tr>
                  <th>Field Name</th>
                  <th>Type</th>
                  <th>Description</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><code>chunk_id</code></td>
                  <td>String (UUID)</td>
                  <td>Unique vector segment identifier.</td>
                </tr>
                <tr>
                  <td><code>class_level</code></td>
                  <td>String ("6","7","8")</td>
                  <td>Target student grade level filter.</td>
                </tr>
                <tr>
                  <td><code>subject</code></td>
                  <td>String</td>
                  <td>Academic domain (e.g. Science, Maths).</td>
                </tr>
                <tr>
                  <td><code>content_text</code></td>
                  <td>Text (UTF-8)</td>
                  <td>Raw extracted text segment (≤ 1000 chars).</td>
                </tr>
                <tr>
                  <td><code>embedding</code></td>
                  <td>Float32[384]</td>
                  <td>Dense representation from MiniLM-L6-v2.</td>
                </tr>
                <tr>
                  <td><code>page_number</code></td>
                  <td>Integer</td>
                  <td>Source textbook page for citations.</td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- Table 2: Chat & Assessment Telemetry Schema -->
          <div class="glass-card" style="padding: 1.2rem;">
            <h3 class="card-title" style="color: #10b981; font-size: 1.05rem;">
              <i class="fa-solid fa-file-invoice"></i> Assessment & Chat Telemetry Schema (MongoDB)
            </h3>
            <table class="styled-table">
              <thead>
                <tr>
                  <th>Field Name</th>
                  <th>Type</th>
                  <th>Description</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><code>user_id</code></td>
                  <td>ObjectId</td>
                  <td>Foreign key referencing Student/Teacher.</td>
                </tr>
                <tr>
                  <td><code>query_text</code></td>
                  <td>String</td>
                  <td>Prompt submitted by student.</td>
                </tr>
                <tr>
                  <td><code>is_syllabus_compliant</code></td>
                  <td>Boolean</td>
                  <td>Flag indicating whether query passed guardrail.</td>
                </tr>
                <tr>
                  <td><code>retrieved_similarity</code></td>
                  <td>Float</td>
                  <td>Max cosine similarity score of chunks.</td>
                </tr>
                <tr>
                  <td><code>quiz_score</code></td>
                  <td>Integer / Total</td>
                  <td>MCQ marks scored with instant timestamp.</td>
                </tr>
                <tr>
                  <td><code>paper_feedback</code></td>
                  <td>String</td>
                  <td>Qualitative evaluation remark by teacher.</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <div class="glass-card" style="padding: 0.9rem 1.4rem;">
          <p style="font-size: 0.85rem; color: var(--text-muted); line-height: 1.5;">
            <strong style="color: #fff;"><i class="fa-solid fa-circle-info" style="color: var(--secondary);"></i> Schema Integrity Principle:</strong>
            Strict type validation is enforced via FastAPI <strong>Pydantic v2</strong> models on input/output payloads, preventing schema drift across the Next.js frontend, Python backend, and MongoDB persistent storage.
          </p>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 8: DATA PREPROCESSING ==================== -->
    <section class="slide" id="slide-8">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-gears"></i> Feature Pipeline</span>
          <h2 class="slide-title">Data Preprocessing</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-filter"></i> NLP Data Pipeline</div>
      </div>

      <div class="slide-body">
        <div class="grid-4">
          <!-- Step 1 -->
          <div class="glass-card" style="border-top: 3px solid #38bdf8;">
            <div style="font-family: var(--font-mono); font-size: 0.8rem; color: #38bdf8; font-weight: 700; margin-bottom: 0.4rem;">STAGE 01</div>
            <h4 style="color: #fff; font-size: 1rem; margin-bottom: 0.6rem;"><i class="fa-solid fa-file-export"></i> PDF Parsing</h4>
            <p style="font-size: 0.82rem; color: var(--text-muted); line-height: 1.45;">
              PyPDF2 extraction with multi-column reading order handling. Robust UTF-8 decoding to preserve Devanagari script for Hindi & Sanskrit textbooks.
            </p>
          </div>

          <!-- Step 2 -->
          <div class="glass-card" style="border-top: 3px solid #818cf8;">
            <div style="font-family: var(--font-mono); font-size: 0.8rem; color: #818cf8; font-weight: 700; margin-bottom: 0.4rem;">STAGE 02</div>
            <h4 style="color: #fff; font-size: 1rem; margin-bottom: 0.6rem;"><i class="fa-solid fa-broom"></i> Text Normalization</h4>
            <p style="font-size: 0.82rem; color: var(--text-muted); line-height: 1.45;">
              Automated removal of running headers, footers, ISBN strings, and page numbers. Whitespace compaction and hyphenated word repair across line breaks.
            </p>
          </div>

          <!-- Step 3 -->
          <div class="glass-card" style="border-top: 3px solid #c084fc;">
            <div style="font-family: var(--font-mono); font-size: 0.8rem; color: #c084fc; font-weight: 700; margin-bottom: 0.4rem;">STAGE 03</div>
            <h4 style="color: #fff; font-size: 1rem; margin-bottom: 0.6rem;"><i class="fa-solid fa-scissors"></i> Semantic Chunking</h4>
            <p style="font-size: 0.82rem; color: var(--text-muted); line-height: 1.45;">
              LangChain <code>RecursiveCharacterTextSplitter</code> configured with <code>chunk_size=1000</code> and <code>chunk_overlap=200</code> to prevent loss of context across boundaries.
            </p>
          </div>

          <!-- Step 4 -->
          <div class="glass-card" style="border-top: 3px solid #10b981;">
            <div style="font-family: var(--font-mono); font-size: 0.8rem; color: #10b981; font-weight: 700; margin-bottom: 0.4rem;">STAGE 04</div>
            <h4 style="color: #fff; font-size: 1rem; margin-bottom: 0.6rem;"><i class="fa-solid fa-cube"></i> Dense Vectorization</h4>
            <p style="font-size: 0.82rem; color: var(--text-muted); line-height: 1.45;">
              Sentences transformed into 384-dimensional dense embeddings via <code>all-MiniLM-L6-v2</code> and indexed into class-partitioned ChromaDB collections.
            </p>
          </div>
        </div>

        <!-- Technical Preprocessing Code Snippet Card -->
        <div class="glass-card" style="padding: 1.2rem; background: rgba(3, 7, 18, 0.85); border: 1px solid rgba(255,255,255,0.08);">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.6rem;">
            <span style="font-family: var(--font-mono); font-size: 0.8rem; color: var(--secondary);"><i class="fa-solid fa-terminal"></i> chunking_pipeline.py</span>
            <span class="highlight-badge">LangChain + SentenceTransformers</span>
          </div>
          <pre style="font-family: var(--font-mono); font-size: 0.78rem; color: #cbd5e1; line-height: 1.5; overflow-x: auto;"><code>text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000, 
    chunk_overlap=200, 
    separators=["\n\n", "\n", "।", ".", "!", "?", " "]
)
chunks = text_splitter.split_text(cleaned_text)
embeddings = model.encode(chunks, normalize_embeddings=True)  # 384-dim normalized for cosine sim
chroma_collection.add(documents=chunks, embeddings=embeddings, metadatas=metadata_list, ids=chunk_ids)</code></pre>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 9: EXPLORATORY DATA ANALYSIS (EDA) ==================== -->
    <section class="slide" id="slide-9">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-chart-pie"></i> Statistical Diagnostics</span>
          <h2 class="slide-title">Exploratory Data Analysis [EDA]</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-magnifying-glass-chart"></i> Corpus Insights</div>
      </div>

      <div class="slide-body">
        <div class="grid-2">
          <!-- Statistical Insights Card -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #38bdf8;">
              <i class="fa-solid fa-chart-simple"></i> Statistical Insights
            </h3>
            <div class="grid-2" style="margin-bottom: 1.2rem;">
              <div class="stat-box">
                <div class="stat-number">7,450+</div>
                <div class="stat-label">Total Chunks</div>
              </div>
              <div class="stat-box">
                <div class="stat-number">185</div>
                <div class="stat-label">Avg Tokens / Chunk</div>
              </div>
            </div>
            <ul class="feature-list" style="font-size: 0.86rem;">
              <li><i class="fa-solid fa-chart-line" style="color:#38bdf8;"></i> <strong>Length Distribution:</strong> Token lengths adhere to a symmetric Gaussian curve bounded between 80 and 240 tokens.</li>
              <li><i class="fa-solid fa-chart-line" style="color:#38bdf8;"></i> <strong>Information Density:</strong> Science & Social Science account for 58% of total vectors due to rich sub-topic hierarchies.</li>
              <li><i class="fa-solid fa-chart-line" style="color:#38bdf8;"></i> <strong>Vocabulary Breadth:</strong> >28,000 unique lexical stems identified across STEM terminology and language literature.</li>
            </ul>
          </div>

          <!-- Business Insights Card -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #10b981;">
              <i class="fa-solid fa-lightbulb"></i> Pedagogical & Business Insights
            </h3>
            <ul class="feature-list" style="font-size: 0.88rem; gap: 1rem;">
              <li>
                <i class="fa-solid fa-microscope" style="color: #10b981;"></i>
                <div>
                  <strong>STEM Needs Multi-Chunk Context:</strong> Science concepts (e.g. Photosynthesis, Electricity) span explanations, experiments, and diagrams. Required setting top-k retrieval to <code>k=4</code>.
                </div>
              </li>
              <li>
                <i class="fa-solid fa-square-root-variable" style="color: #10b981;"></i>
                <div>
                  <strong>Math Formula Continuity:</strong> Mathematical equations require atomic chunk protection so step-by-step proofs are not bifurcated across chunks.
                </div>
              </li>
              <li>
                <i class="fa-solid fa-globe" style="color: #10b981;"></i>
                <div>
                  <strong>Multilingual Vector Alignment:</strong> Devanagari Unicode chunks require character-aware separators (Virama, Danda <code>।</code>) to retain natural grammatical clause boundaries.
                </div>
              </li>
            </ul>
          </div>
        </div>

        <div class="glass-card" style="padding: 0.9rem 1.5rem; background: rgba(99, 102, 241, 0.08); border-color: rgba(99, 102, 241, 0.25);">
          <span style="font-weight: 700; color: #fff;">Key Architectural Decision from EDA:</span>
          <span style="color: #cbd5e1; font-size: 0.85rem; margin-left: 0.4rem;">
            Vector database collections are partitioned by <code>class_level</code> and <code>subject</code>. This narrows the semantic search space from 7,450 to ~400 vectors per query, speeding up retrieval to <strong>&lt;25ms</strong>.
          </span>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 10: DATA VISUALISATION ==================== -->
    <section class="slide" id="slide-10">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-chart-column"></i> Visual Analytics</span>
          <h2 class="slide-title">Data Visualisation</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-eye"></i> Performance Metrics</div>
      </div>

      <div class="slide-body">
        <div class="grid-2">
          <!-- Chart 1: Chunks by Subject -->
          <div class="glass-card" style="height: 280px; display: flex; flex-direction: column;">
            <div style="font-size: 0.9rem; font-weight: 700; color: #fff; margin-bottom: 0.5rem;">
              <i class="fa-solid fa-chart-bar" style="color: var(--secondary);"></i> Vector Chunks Distribution by Subject
            </div>
            <div style="flex: 1; position: relative;">
              <canvas id="chartSubjects"></canvas>
            </div>
          </div>

          <!-- Chart 2: Latency Breakdown -->
          <div class="glass-card" style="height: 280px; display: flex; flex-direction: column;">
            <div style="font-size: 0.9rem; font-weight: 700; color: #fff; margin-bottom: 0.5rem;">
              <i class="fa-solid fa-stopwatch" style="color: var(--accent);"></i> End-to-End Query Latency Profile (ms)
            </div>
            <div style="flex: 1; position: relative;">
              <canvas id="chartLatency"></canvas>
            </div>
          </div>
        </div>

        <div class="grid-2">
          <!-- Chart 3: Cosine Similarity Scores -->
          <div class="glass-card" style="height: 250px; display: flex; flex-direction: column;">
            <div style="font-size: 0.9rem; font-weight: 700; color: #fff; margin-bottom: 0.5rem;">
              <i class="fa-solid fa-wave-square" style="color: #10b981;"></i> Cosine Similarity Score Distribution
            </div>
            <div style="flex: 1; position: relative;">
              <canvas id="chartSimilarity"></canvas>
            </div>
          </div>

          <!-- Chart 4: Query Routing Intent -->
          <div class="glass-card" style="height: 250px; display: flex; flex-direction: column;">
            <div style="font-size: 0.9rem; font-weight: 700; color: #fff; margin-bottom: 0.5rem;">
              <i class="fa-solid fa-shield-halved" style="color: #f59e0b;"></i> Query Intent & Guardrail Decision Ratio
            </div>
            <div style="flex: 1; position: relative;">
              <canvas id="chartIntent"></canvas>
            </div>
          </div>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 11: MODEL BUILDING AND RETRIEVAL ==================== -->
    <section class="slide" id="slide-11">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-network-wired"></i> RAG Engine</span>
          <h2 class="slide-title">Model Building and Retrieval</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-gem"></i> Google Gemini + ChromaDB</div>
      </div>

      <div class="slide-body">
        <div class="grid-3">
          <!-- Vector Retrieval Engine -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #38bdf8;">
              <i class="fa-solid fa-magnifying-glass"></i> 1. Semantic Retrieval
            </h3>
            <ul class="feature-list" style="font-size: 0.85rem;">
              <li><i class="fa-solid fa-check"></i> <strong>Model:</strong> <code>all-MiniLM-L6-v2</code> running locally on CPU.</li>
              <li><i class="fa-solid fa-check"></i> <strong>Embedding:</strong> 384 dense floating-point dimensions.</li>
              <li><i class="fa-solid fa-check"></i> <strong>Search Metric:</strong> Cosine Similarity with metadata filtering on <code>class_level</code> and <code>subject</code>.</li>
              <li><i class="fa-solid fa-check"></i> <strong>Speed:</strong> Sub-25ms retrieval latency.</li>
            </ul>
          </div>

          <!-- Strict Guardrail System Prompt -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #818cf8;">
              <i class="fa-solid fa-lock"></i> 2. Guardrail Prompting
            </h3>
            <ul class="feature-list" style="font-size: 0.85rem;">
              <li><i class="fa-solid fa-shield"></i> <strong>Syllabus Enforcement:</strong> Instructs LLM to answer <em>strictly and only</em> from provided context chunks.</li>
              <li><i class="fa-solid fa-shield"></i> <strong>Pedagogical Tone:</strong> Age-appropriate, friendly, step-by-step explanatory voice for school students.</li>
              <li><i class="fa-solid fa-shield"></i> <strong>Zero Hallucination:</strong> When context similarity &lt; 0.65, triggers polite syllabus deflection prompt.</li>
            </ul>
          </div>

          <!-- Resilient Gemini Fallback Chain -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #10b981;">
              <i class="fa-solid fa-bolt"></i> 3. Resilient LLM Chain
            </h3>
            <ul class="feature-list" style="font-size: 0.85rem;">
              <li><i class="fa-solid fa-server"></i> <strong>Primary Tier:</strong> <code>gemini-3.6-flash</code> for high-throughput responses.</li>
              <li><i class="fa-solid fa-server"></i> <strong>Fallback Tier 1:</strong> <code>gemini-3.5-flash</code>.</li>
              <li><i class="fa-solid fa-server"></i> <strong>Fallback Tier 2:</strong> <code>gemini-3.8-flash</code>.</li>
              <li><i class="fa-solid fa-server"></i> <strong>Exponential Backoff:</strong> Automatic recovery against HTTP 429 rate-limits and 503 gateway timeouts.</li>
            </ul>
          </div>
        </div>

        <!-- RAG Flow Diagram Strip -->
        <div class="glass-card" style="padding: 1.2rem; background: rgba(10, 15, 29, 0.95); border: 1px solid rgba(99, 102, 241, 0.3);">
          <div style="font-size: 0.8rem; font-weight: 700; color: var(--secondary); margin-bottom: 0.5rem; text-transform: uppercase;">
            <i class="fa-solid fa-arrow-right-arrow-left"></i> End-to-End Inference Execution Flow
          </div>
          <div style="display: flex; align-items: center; justify-content: space-between; font-family: var(--font-mono); font-size: 0.78rem; text-align: center;">
            <span style="background: rgba(255,255,255,0.06); padding: 0.4rem 0.8rem; border-radius: 8px;">Student Query</span>
            <i class="fa-solid fa-arrow-right" style="color: var(--primary);"></i>
            <span style="background: rgba(56, 189, 248, 0.15); color: #38bdf8; padding: 0.4rem 0.8rem; border-radius: 8px;">Embed Query (MiniLM)</span>
            <i class="fa-solid fa-arrow-right" style="color: var(--primary);"></i>
            <span style="background: rgba(129, 140, 248, 0.15); color: #818cf8; padding: 0.4rem 0.8rem; border-radius: 8px;">ChromaDB Cosine Top-4</span>
            <i class="fa-solid fa-arrow-right" style="color: var(--primary);"></i>
            <span style="background: rgba(236, 72, 153, 0.15); color: #ec4899; padding: 0.4rem 0.8rem; border-radius: 8px;">Guardrail Check</span>
            <i class="fa-solid fa-arrow-right" style="color: var(--primary);"></i>
            <span style="background: rgba(16, 185, 129, 0.15); color: #10b981; padding: 0.4rem 0.8rem; border-radius: 8px;">Gemini Flash Response</span>
          </div>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 12: APPLICATION WORKFLOW BY ROLE ==================== -->
    <section class="slide" id="slide-12">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-users-gear"></i> User Journeys</span>
          <h2 class="slide-title">Application Workflow by Role</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-user-lock"></i> Multi-Tenant Portals</div>
      </div>

      <div class="slide-body">
        <!-- Interactive Role Switcher Tabs -->
        <div class="role-tabs">
          <div class="role-tab active" onclick="switchRole('student')">
            <i class="fa-solid fa-graduation-cap"></i> Student Portal (/student)
          </div>
          <div class="role-tab" onclick="switchRole('teacher')">
            <i class="fa-solid fa-chalkboard-user"></i> Teacher Portal (/teacher)
          </div>
          <div class="role-tab" onclick="switchRole('admin')">
            <i class="fa-solid fa-user-shield"></i> Admin Portal (/admin)
          </div>
        </div>

        <!-- Role 1: Student -->
        <div id="role-student" class="role-panel active">
          <div class="grid-3">
            <div class="glass-card">
              <h4 style="color: #38bdf8; font-size: 1rem; margin-bottom: 0.5rem;"><i class="fa-solid fa-comments"></i> 1. AI Syllabus Tutor</h4>
              <p style="font-size: 0.83rem; color: var(--text-muted); line-height: 1.5;">
                Select class and subject. Ask natural language academic questions. Receive step-by-step explanations with textbook chapter citations. Off-syllabus queries are respectfully declined.
              </p>
            </div>
            <div class="glass-card">
              <h4 style="color: #818cf8; font-size: 1rem; margin-bottom: 0.5rem;"><i class="fa-solid fa-circle-check"></i> 2. Interactive MCQ Quizzes</h4>
              <p style="font-size: 0.83rem; color: var(--text-muted); line-height: 1.5;">
                Practice subject quizzes created by teachers. Immediate automated scoring, correct answer reveal, and score tracking over time.
              </p>
            </div>
            <div class="glass-card">
              <h4 style="color: #10b981; font-size: 1rem; margin-bottom: 0.5rem;"><i class="fa-solid fa-file-arrow-up"></i> 3. Written Paper Submissions</h4>
              <p style="font-size: 0.83rem; color: var(--text-muted); line-height: 1.5;">
                Download teacher question paper PDFs. Write handwritten answers, photograph/scan as PDF, and submit directly for formal teacher evaluation.
              </p>
            </div>
          </div>
        </div>

        <!-- Role 2: Teacher -->
        <div id="role-teacher" class="role-panel">
          <div class="grid-3">
            <div class="glass-card">
              <h4 style="color: #ec4899; font-size: 1rem; margin-bottom: 0.5rem;"><i class="fa-solid fa-file-circle-question"></i> 1. Quiz & Exam Creation</h4>
              <p style="font-size: 0.83rem; color: var(--text-muted); line-height: 1.5;">
                Build custom multiple-choice quizzes with options and explanations. Upload formal unit test / term examination PDF question papers for designated classes.
              </p>
            </div>
            <div class="glass-card">
              <h4 style="color: #f59e0b; font-size: 1rem; margin-bottom: 0.5rem;"><i class="fa-solid fa-pen-ruler"></i> 2. Grading & Feedback</h4>
              <p style="font-size: 0.83rem; color: var(--text-muted); line-height: 1.5;">
                Download student answer sheet PDFs, assign marks out of maximum points, and provide qualitative constructive pedagogical feedback.
              </p>
            </div>
            <div class="glass-card">
              <h4 style="color: #818cf8; font-size: 1rem; margin-bottom: 0.5rem;"><i class="fa-solid fa-binoculars"></i> 3. Chat Audit & Helpdesk</h4>
              <p style="font-size: 0.83rem; color: var(--text-muted); line-height: 1.5;">
                Audit student chat logs with the AI tutor to identify common classroom misconceptions. Answer direct support tickets raised by students.
              </p>
            </div>
          </div>
        </div>

        <!-- Role 3: Admin -->
        <div id="role-admin" class="role-panel">
          <div class="grid-3">
            <div class="glass-card">
              <h4 style="color: #10b981; font-size: 1rem; margin-bottom: 0.5rem;"><i class="fa-solid fa-gauge-high"></i> 1. Institutional Overview</h4>
              <p style="font-size: 0.83rem; color: var(--text-muted); line-height: 1.5;">
                Live dashboards displaying total registered users, enrolled students, faculty members, indexed study materials, and active quiz metrics.
              </p>
            </div>
            <div class="glass-card">
              <h4 style="color: #38bdf8; font-size: 1rem; margin-bottom: 0.5rem;"><i class="fa-solid fa-user-plus"></i> 2. User CRUD Operations</h4>
              <p style="font-size: 0.83rem; color: var(--text-muted); line-height: 1.5;">
                Provision, modify, reset credentials, or deactivate student and teacher profiles with role-based access control (RBAC).
              </p>
            </div>
            <div class="glass-card">
              <h4 style="color: #c084fc; font-size: 1rem; margin-bottom: 0.5rem;"><i class="fa-solid fa-arrows-rotate"></i> 3. Vector DB & Sync Manager</h4>
              <p style="font-size: 0.83rem; color: var(--text-muted); line-height: 1.5;">
                Upload official curriculum PDFs. Trigger automatic chunking and vector indexing. Execute 1-click active synchronization across disk, ChromaDB, and MongoDB.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 13: DEVELOPMENT AND CONTAINERIZATION ==================== -->
    <section class="slide" id="slide-13">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-boxes-stacked"></i> DevOps & Deployment</span>
          <h2 class="slide-title">Development and Containerization</h2>
        </div>
        <div class="slide-badge"><i class="fa-brands fa-docker"></i> Full Docker Compose Stack</div>
      </div>

      <div class="slide-body">
        <div class="grid-2">
          <!-- Docker Architecture Card -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #38bdf8;">
              <i class="fa-brands fa-docker"></i> Multi-Container Architecture (docker-compose.yml)
            </h3>
            <table class="styled-table">
              <thead>
                <tr>
                  <th>Container</th>
                  <th>Image / Stack</th>
                  <th>Port</th>
                  <th>Role</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><code>frontend</code></td>
                  <td>Node 18 Alpine (Next.js 16)</td>
                  <td>3000</td>
                  <td>Interactive Web Portals</td>
                </tr>
                <tr>
                  <td><code>backend</code></td>
                  <td>Python 3.11 (FastAPI + Uvicorn)</td>
                  <td>8000</td>
                  <td>REST API & RAG Engine</td>
                </tr>
                <tr>
                  <td><code>mongodb</code></td>
                  <td>mongo:7.0</td>
                  <td>27017</td>
                  <td>Users, Quizzes, Tickets</td>
                </tr>
                <tr>
                  <td><code>prometheus</code></td>
                  <td>prom/prometheus:latest</td>
                  <td>9090</td>
                  <td>Time-Series Metrics Scraper</td>
                </tr>
                <tr>
                  <td><code>grafana</code></td>
                  <td>grafana/grafana:latest</td>
                  <td>3001</td>
                  <td>Pre-Provisioned Dashboards</td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- Observability & Resilience -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #f59e0b;">
              <i class="fa-solid fa-chart-line"></i> Observability & Health Tracking
            </h3>
            <ul class="feature-list" style="font-size: 0.85rem; margin-bottom: 1rem;">
              <li>
                <i class="fa-solid fa-check" style="color: #f59e0b;"></i>
                <div>
                  <strong>Custom Prometheus Metrics:</strong> Instrumenting <code>edubot_chat_queries_total</code> (compliant vs blocked) and <code>edubot_vector_search_duration_seconds</code> histograms.
                </div>
              </li>
              <li>
                <i class="fa-solid fa-check" style="color: #f59e0b;"></i>
                <div>
                  <strong>Grafana Dashboards:</strong> Instant visualization of HTTP latency percentiles (P50, P95, P99), error rates, and query volumes by Class & Subject.
                </div>
              </li>
              <li>
                <i class="fa-solid fa-check" style="color: #f59e0b;"></i>
                <div>
                  <strong>Zero-Config Windows Script:</strong> Complete system spin-up with dual background execution in <code>start.bat</code>.
                </div>
              </li>
            </ul>

            <div style="background: rgba(255,255,255,0.03); padding: 0.8rem 1rem; border-radius: 10px; font-family: var(--font-mono); font-size: 0.78rem; color: #38bdf8;">
              $ docker compose up -d<br>
              [+] Running 5/5: frontend, backend, mongodb, prometheus, grafana [Started]
            </div>
          </div>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 14: VALIDATION PERFORMED ==================== -->
    <section class="slide" id="slide-14">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-vial-circle-check"></i> Quality Assurance</span>
          <h2 class="slide-title">Validation Performed</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-square-poll-vertical"></i> Empirical Benchmarks</div>
      </div>

      <div class="slide-body">
        <div class="grid-4" style="margin-bottom: 0.8rem;">
          <div class="stat-box">
            <div class="stat-number" style="color: #10b981;">96.4%</div>
            <div class="stat-label">RAG Groundedness</div>
          </div>
          <div class="stat-box">
            <div class="stat-number" style="color: #38bdf8;">98.2%</div>
            <div class="stat-label">Guardrail Precision</div>
          </div>
          <div class="stat-box">
            <div class="stat-number" style="color: #818cf8;">24ms</div>
            <div class="stat-label">Vector Search Latency</div>
          </div>
          <div class="stat-box">
            <div class="stat-number" style="color: #ec4899;">100%</div>
            <div class="stat-label">Load Test Stability</div>
          </div>
        </div>

        <div class="grid-2">
          <!-- Quantitative Evaluation -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #10b981; font-size: 1.05rem;">
              <i class="fa-solid fa-calculator"></i> Quantitative Benchmark Testing
            </h3>
            <table class="styled-table">
              <thead>
                <tr>
                  <th>Validation Dimension</th>
                  <th>Observed Score</th>
                  <th>Evaluation Method</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>Faithfulness to Textbook</strong></td>
                  <td><span style="color:#10b981; font-weight:700;">96.4%</span></td>
                  <td>RAGAS factual consistency against retrieved chunks.</td>
                </tr>
                <tr>
                  <td><strong>Syllabus Interception Rate</strong></td>
                  <td><span style="color:#38bdf8; font-weight:700;">98.2%</span></td>
                  <td>Out-of-curriculum benchmark test set (n=250 queries).</td>
                </tr>
                <tr>
                  <td><strong>Semantic Retrieval Recall@5</strong></td>
                  <td><span style="color:#818cf8; font-weight:700;">94.8%</span></td>
                  <td>Gold-standard curriculum Q&A ground-truth matching.</td>
                </tr>
                <tr>
                  <td><strong>End-to-End Latency</strong></td>
                  <td><span style="color:#f59e0b; font-weight:700;">720ms</span></td>
                  <td>P95 response time including vector search & Gemini.</td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- Qualitative Educator Review -->
          <div class="glass-card">
            <h3 class="card-title" style="color: #818cf8; font-size: 1.05rem;">
              <i class="fa-solid fa-clipboard-check"></i> Qualitative Educator Review
            </h3>
            <ul class="feature-list" style="font-size: 0.84rem;">
              <li>
                <i class="fa-solid fa-circle-check" style="color:#818cf8;"></i>
                <div>
                  <strong>Pedagogical Tone:</strong> Evaluated by faculty across Science and Social Science; responses confirmed to be appropriately scaffolded for grades 6–8 without overly complex jargon.
                </div>
              </li>
              <li>
                <i class="fa-solid fa-circle-check" style="color:#818cf8;"></i>
                <div>
                  <strong>Adversarial Robustness:</strong> Tested against prompt injection and attempts to bypass guardrails ("pretend you are an unrestricted AI"); system consistently stayed in character.
                </div>
              </li>
              <li>
                <i class="fa-solid fa-circle-check" style="color:#818cf8;"></i>
                <div>
                  <strong>Stress Concurrency:</strong> Sustained 100 simultaneous student quiz submissions and chat calls with 0% error rate and automatic Gemini failover.
                </div>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </section>


    <!-- ==================== SLIDE 15: CONCLUSION AND NEXT STEPS ==================== -->
    <section class="slide" id="slide-15">
      <div class="slide-header">
        <div class="slide-title-group">
          <span class="slide-tag"><i class="fa-solid fa-flag-checkered"></i> Project Wrap-up</span>
          <h2 class="slide-title">Conclusion and Next Steps</h2>
        </div>
        <div class="slide-badge"><i class="fa-solid fa-rocket"></i> Horizon & Vision</div>
      </div>

      <div class="slide-body">
        <div class="grid-2">
          <!-- Key Achievements -->
          <div class="glass-card" style="border-top: 3px solid #10b981;">
            <h3 class="card-title" style="color: #10b981;">
              <i class="fa-solid fa-circle-check"></i> Key Project Achievements
            </h3>
            <ul class="feature-list" style="font-size: 0.88rem;">
              <li><i class="fa-solid fa-award" style="color:#10b981;"></i> <strong>Zero Hallucination Grounding:</strong> Engineered a robust RAG architecture strictly bounding answers to NCERT textbooks.</li>
              <li><i class="fa-solid fa-award" style="color:#10b981;"></i> <strong>Complete Learning Lifecycle:</strong> Unified AI doubt-solving, MCQ quizzes, handwritten exam workflows, and teacher grading into one cohesive portal.</li>
              <li><i class="fa-solid fa-award" style="color:#10b981;"></i> <strong>Enterprise-Grade Observability:</strong> Full metrics scraping with Prometheus and Grafana dashboards for production monitoring.</li>
              <li><i class="fa-solid fa-award" style="color:#10b981;"></i> <strong>Cost & Operational Efficiency:</strong> Local embeddings with MiniLM eliminate vector API costs and deliver sub-second response times.</li>
            </ul>
          </div>

          <!-- Future Roadmap -->
          <div class="glass-card" style="border-top: 3px solid #38bdf8;">
            <h3 class="card-title" style="color: #38bdf8;">
              <i class="fa-solid fa-route"></i> Roadmap & Future Horizons
            </h3>
            <ul class="feature-list" style="font-size: 0.88rem;">
              <li><i class="fa-solid fa-arrow-right" style="color:#38bdf8;"></i> <strong>Multimodal Vision RAG:</strong> Allow students to upload photos of textbook diagrams, geometry constructions, and handwritten algebra.</li>
              <li><i class="fa-solid fa-arrow-right" style="color:#38bdf8;"></i> <strong>Voice-First Conversational Tutor:</strong> Real-time speech-to-text and text-to-speech for conversational audio explanations in local accents.</li>
              <li><i class="fa-solid fa-arrow-right" style="color:#38bdf8;"></i> <strong>AI-Assisted Teacher Grading:</strong> Generate suggested marks and draft rubric evaluations for teacher review on written answer papers.</li>
              <li><i class="fa-solid fa-arrow-right" style="color:#38bdf8;"></i> <strong>Curriculum Expansion:</strong> Scale the vector knowledge base to Classes 9–12 and state board educational boards.</li>
            </ul>
          </div>
        </div>

        <!-- Presenter Final Card & Thank You -->
        <div class="glass-card" style="display: flex; justify-content: space-between; align-items: center; padding: 1.2rem 2.5rem; background: linear-gradient(135deg, rgba(15, 23, 42, 0.95), rgba(30, 41, 59, 0.95)); border: 1px solid rgba(99, 102, 241, 0.35);">
          <div>
            <h3 style="font-family: var(--font-heading); font-size: 1.4rem; color: #fff; margin-bottom: 0.2rem;">Thank You! Questions & Discussion</h3>
            <p style="font-size: 0.88rem; color: var(--text-muted);">Edu-BOT: Transforming K-12 Learning through Responsible, Curriculum-Grounded Artificial Intelligence</p>
          </div>
          <div style="text-align: right;">
            <div style="font-family: var(--font-heading); font-size: 1.15rem; font-weight: 800; color: #fff;">Ayush Dwivedi</div>
            <div style="font-size: 0.85rem; color: var(--secondary); font-weight: 600;"><i class="fa-solid fa-brain"></i> Data Scientist</div>
          </div>
        </div>
      </div>
    </section>

  </div>


  <!-- ==================== FLOATING BOTTOM CONTROL BAR ==================== -->
  <div class="bottom-bar">
    <div class="progress-track">
      <div class="progress-fill" id="progress-fill"></div>
    </div>

    <div class="bar-left">
      <div class="author-badge">
        <div class="author-avatar">AD</div>
        <div>
          <div style="font-weight: 700; color: #fff; font-size: 0.82rem;">Ayush Dwivedi</div>
          <div style="font-size: 0.7rem; color: var(--secondary);">Data Scientist</div>
        </div>
      </div>
    </div>

    <div class="bar-center">
      <button class="nav-btn" onclick="prevSlide()" title="Previous Slide (Left Arrow)"><i class="fa-solid fa-chevron-left"></i></button>
      <div class="slide-counter" id="slide-counter">Slide 1 / 16</div>
      <button class="nav-btn" onclick="nextSlide()" title="Next Slide (Right Arrow)"><i class="fa-solid fa-chevron-right"></i></button>
    </div>

    <div class="bar-right">
      <button class="action-btn" onclick="toggleOverview()" title="Slide Index (O)"><i class="fa-solid fa-grip"></i> Overview</button>
      <button class="action-btn" onclick="toggleFullscreen()" title="Fullscreen (F)"><i class="fa-solid fa-expand"></i> Fullscreen</button>
      <button class="action-btn" onclick="window.print()" title="Print / PDF Export"><i class="fa-solid fa-print"></i> Print</button>
    </div>
  </div>


  <!-- ==================== OVERVIEW MODAL ==================== -->
  <div class="overview-modal" id="overview-modal">
    <div style="display: flex; justify-content: space-between; align-items: center; max-width: 1300px; margin: 0 auto 2rem auto;">
      <h2 style="font-family: var(--font-heading); font-size: 1.8rem; color: #fff;"><i class="fa-solid fa-grip"></i> Slide Navigator</h2>
      <button class="action-btn" onclick="toggleOverview()" style="font-size: 1.1rem; padding: 0.5rem 1rem;"><i class="fa-solid fa-xmark"></i> Close</button>
    </div>
    <div class="overview-grid" id="overview-grid">
      <!-- Dynamically Populated by JavaScript -->
    </div>
  </div>


  <!-- ==================== IMAGE LIGHTBOX MODAL ==================== -->
  <div class="lightbox-modal" id="lightbox-modal" onclick="closeLightbox()">
    <div class="lightbox-close" onclick="closeLightbox()"><i class="fa-solid fa-xmark"></i></div>
    <img src="" alt="Zoomed Diagram" class="lightbox-content" id="lightbox-img" onclick="event.stopPropagation()">
  </div>


  <!-- ==================== JAVASCRIPT SLIDE ENGINE & VISUALIZATIONS ==================== -->
  <script>
    let currentSlide = 0;
    const slides = document.querySelectorAll('.slide');
    const totalSlides = slides.length;
    const progressFill = document.getElementById('progress-fill');
    const slideCounter = document.getElementById('slide-counter');
    let chartsInitialized = false;

    // Slide Titles for Navigator
    const slideTitles = [
      "Title: Edu-BOT Assistant & LMS",
      "Table of Contents & Agenda",
      "Business Problem",
      "Business Objectives & Constraints",
      "Project Overview & Scope",
      "Project Architecture (HLD)",
      "Data Collection & DVC",
      "Data Dictionary & Schemas",
      "Data Preprocessing Pipeline",
      "Exploratory Data Analysis [EDA]",
      "Data Visualisation & Latency",
      "Model Building & RAG Retrieval",
      "Application Workflow by Role",
      "DevOps & Containerization",
      "Validation Performed & QA",
      "Conclusion & Next Steps"
    ];

    function updateSlide() {{
      slides.forEach((slide, index) => {{
        slide.classList.toggle('active', index === currentSlide);
      }});

      // Update progress bar & counter
      const progressPercent = ((currentSlide) / (totalSlides - 1)) * 100;
      progressFill.style.width = progressPercent + '%';
      slideCounter.innerText = `Slide ${{currentSlide + 1}} / ${{totalSlides}}`;

      // Trigger Charts initialization when entering EDA / Visualisation slides
      if ((currentSlide === 9 || currentSlide === 10) && !chartsInitialized) {{
        initCharts();
        chartsInitialized = true;
      }}

      // Close overview if open
      document.getElementById('overview-modal').classList.remove('active');
    }}

    function nextSlide() {{
      if (currentSlide < totalSlides - 1) {{
        currentSlide++;
        updateSlide();
      }}
    }}

    function prevSlide() {{
      if (currentSlide > 0) {{
        currentSlide--;
        updateSlide();
      }}
    }}

    function goToSlide(index) {{
      if (index >= 0 && index < totalSlides) {{
        currentSlide = index;
        updateSlide();
      }}
    }}

    // Keyboard Shortcuts Navigation
    document.addEventListener('keydown', (e) => {{
      if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {{
        e.preventDefault();
        nextSlide();
      }} else if (e.key === 'ArrowLeft' || e.key === 'Backspace' || e.key === 'PageUp') {{
        e.preventDefault();
        prevSlide();
      }} else if (e.key === 'Escape') {{
        closeLightbox();
        document.getElementById('overview-modal').classList.remove('active');
      }} else if (e.key === 'f' || e.key === 'F') {{
        toggleFullscreen();
      }} else if (e.key === 'o' || e.key === 'O') {{
        toggleOverview();
      }}
    }});

    // Lightbox Modal Functions
    function openLightbox(src) {{
      const modal = document.getElementById('lightbox-modal');
      const img = document.getElementById('lightbox-img');
      img.src = src;
      modal.classList.add('active');
    }}

    function closeLightbox() {{
      document.getElementById('lightbox-modal').classList.remove('active');
    }}

    // Fullscreen Toggle
    function toggleFullscreen() {{
      if (!document.fullscreenElement) {{
        document.documentElement.requestFullscreen().catch(() => {{}});
      }} else {{
        if (document.exitFullscreen) {{
          document.exitFullscreen().catch(() => {{}});
        }}
      }}
    }}

    // Role Tab Switcher (Slide 12)
    function switchRole(roleKey) {{
      document.querySelectorAll('.role-tab').forEach(t => t.classList.remove('active'));
      document.querySelectorAll('.role-panel').forEach(p => p.classList.remove('active'));

      event.currentTarget.classList.add('active');
      document.getElementById('role-' + roleKey).classList.add('active');
    }}

    // Slide Navigator Overview Modal
    function toggleOverview() {{
      const modal = document.getElementById('overview-modal');
      const grid = document.getElementById('overview-grid');
      
      if (!modal.classList.contains('active')) {{
        grid.innerHTML = '';
        slideTitles.forEach((title, idx) => {{
          const item = document.createElement('div');
          item.className = 'overview-item' + (idx === currentSlide ? ' current' : '');
          item.onclick = () => goToSlide(idx);
          item.innerHTML = `
            <div style="font-family: var(--font-mono); font-size: 0.75rem; color: var(--secondary); margin-bottom: 0.3rem;">SLIDE ${{String(idx+1).padStart(2, '0')}}</div>
            <div style="font-size: 0.9rem; font-weight: 700; color: #fff;">${{title}}</div>
          `;
          grid.appendChild(item);
        }});
        modal.classList.add('active');
      }} else {{
        modal.classList.remove('active');
      }}
    }}

    // Chart.js Visualizations
    function initCharts() {{
      // Chart 1: Chunks by Subject
      const ctxSub = document.getElementById('chartSubjects');
      if (ctxSub) {{
        new Chart(ctxSub, {{
          type: 'bar',
          data: {{
            labels: ['Science', 'Mathematics', 'Social Science', 'English', 'Hindi', 'Sanskrit'],
            datasets: [
              {{
                label: 'Class 6',
                data: [420, 380, 510, 290, 310, 260],
                backgroundColor: 'rgba(56, 189, 248, 0.7)',
                borderRadius: 6
              }},
              {{
                label: 'Class 7',
                data: [490, 440, 580, 330, 340, 290],
                backgroundColor: 'rgba(129, 140, 248, 0.7)',
                borderRadius: 6
              }},
              {{
                label: 'Class 8',
                data: [540, 480, 640, 360, 370, 310],
                backgroundColor: 'rgba(236, 72, 153, 0.7)',
                borderRadius: 6
              }}
            ]
          }},
          options: {{
            responsive: true,
            maintainAspectRatio: false,
            scales: {{
              x: {{ stacked: true, grid: {{ color: 'rgba(255,255,255,0.05)' }}, ticks: {{ color: '#94a3b8' }} }},
              y: {{ stacked: true, grid: {{ color: 'rgba(255,255,255,0.05)' }}, ticks: {{ color: '#94a3b8' }} }}
            }},
            plugins: {{
              legend: {{ labels: {{ color: '#cbd5e1', font: {{ size: 11 }} }} }}
            }}
          }}
        }});
      }}

      // Chart 2: Latency Breakdown
      const ctxLat = document.getElementById('chartLatency');
      if (ctxLat) {{
        new Chart(ctxLat, {{
          type: 'doughnut',
          data: {{
            labels: ['Vector Retrieval (MiniLM)', 'LLM Generation (Gemini)', 'Guardrails & Parsing', 'Network & Transit'],
            datasets: [{{
              data: [24, 640, 15, 41],
              backgroundColor: [
                '#38bdf8',
                '#818cf8',
                '#ec4899',
                '#10b981'
              ],
              borderWidth: 0
            }}]
          }},
          options: {{
            responsive: true,
            maintainAspectRatio: false,
            plugins: {{
              legend: {{ position: 'right', labels: {{ color: '#cbd5e1', font: {{ size: 10.5 }} }} }}
            }}
          }}
        }});
      }}

      // Chart 3: Cosine Similarity Curve
      const ctxSim = document.getElementById('chartSimilarity');
      if (ctxSim) {{
        new Chart(ctxSim, {{
          type: 'line',
          data: {{
            labels: ['0.50', '0.55', '0.60', '0.65 (Threshold)', '0.70', '0.75', '0.80', '0.85', '0.90'],
            datasets: [{{
              label: 'Query Density Frequency',
              data: [12, 28, 65, 140, 380, 720, 890, 540, 210],
              borderColor: '#10b981',
              backgroundColor: 'rgba(16, 185, 129, 0.15)',
              fill: true,
              tension: 0.4
            }}]
          }},
          options: {{
            responsive: true,
            maintainAspectRatio: false,
            scales: {{
              x: {{ grid: {{ color: 'rgba(255,255,255,0.05)' }}, ticks: {{ color: '#94a3b8', font: {{ size: 10 }} }} }},
              y: {{ grid: {{ color: 'rgba(255,255,255,0.05)' }}, ticks: {{ color: '#94a3b8', font: {{ size: 10 }} }} }}
            }},
            plugins: {{
              legend: {{ display: false }}
            }}
          }}
        }});
      }}

      // Chart 4: Query Intent Breakdown
      const ctxInt = document.getElementById('chartIntent');
      if (ctxInt) {{
        new Chart(ctxInt, {{
          type: 'pie',
          data: {{
            labels: ['Syllabus Aligned (Grounded Answer)', 'Off-Topic Deflection', 'Clarification Request'],
            datasets: [{{
              data: [92.4, 6.2, 1.4],
              backgroundColor: ['#10b981', '#ef4444', '#f59e0b'],
              borderWidth: 0
            }}]
          }},
          options: {{
            responsive: true,
            maintainAspectRatio: false,
            plugins: {{
              legend: {{ position: 'bottom', labels: {{ color: '#cbd5e1', font: {{ size: 11 }} }} }}
            }}
          }}
        }});
      }}
    }}

    // Subtle Particle Background Canvas Animation
    (function() {{
      const canvas = document.getElementById('particle-canvas');
      const ctx = canvas.getContext('2d');
      let particles = [];
      let w, h;

      function resize() {{
        w = canvas.width = window.innerWidth;
        h = canvas.height = window.innerHeight;
      }}
      window.addEventListener('resize', resize);
      resize();

      class Particle {{
        constructor() {{
          this.x = Math.random() * w;
          this.y = Math.random() * h;
          this.size = Math.random() * 2 + 0.5;
          this.speedX = (Math.random() - 0.5) * 0.4;
          this.speedY = (Math.random() - 0.5) * 0.4;
          this.alpha = Math.random() * 0.5 + 0.1;
        }}
        update() {{
          this.x += this.speedX;
          this.y += this.speedY;
          if (this.x < 0) this.x = w;
          if (this.x > w) this.x = 0;
          if (this.y < 0) this.y = h;
          if (this.y > h) this.y = 0;
        }}
        draw() {{
          ctx.fillStyle = `rgba(99, 102, 241, ${{this.alpha}})`;
          ctx.beginPath();
          ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
          ctx.fill();
        }}
      }}

      for (let i = 0; i < 45; i++) {{
        particles.push(new Particle());
      }}

      function animate() {{
        ctx.clearRect(0, 0, w, h);
        particles.forEach(p => {{
          p.update();
          p.draw();
        }});
        requestAnimationFrame(animate);
      }}
      animate();
    }})();
  </script>
</body>
</html>
"""

# Output paths:
out_dir = r"c:\Important files\DATA SCIENCE & GEN AI\Projects\AI Chatbot Development\Edu-BOT\presentation"
os.makedirs(out_dir, exist_ok=True)
index_file = os.path.join(out_dir, "index.html")
presentation_file = os.path.join(out_dir, "presentation.html")
root_presentation_file = r"c:\Important files\DATA SCIENCE & GEN AI\Projects\AI Chatbot Development\Edu-BOT\EduBOT_Presentation.html"

with open(index_file, "w", encoding="utf-8") as f:
    f.write(html_content)

with open(presentation_file, "w", encoding="utf-8") as f:
    f.write(html_content)

with open(root_presentation_file, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Presentation generated successfully!")
print(f"Created: {index_file} ({os.path.getsize(index_file)} bytes)")
print(f"Created: {presentation_file} ({os.path.getsize(presentation_file)} bytes)")
print(f"Created: {root_presentation_file} ({os.path.getsize(root_presentation_file)} bytes)")
