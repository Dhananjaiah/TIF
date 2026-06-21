import os

out = r"C:\Users\DhananjaiahMaroju\Downloads\TIF\covers"

covers = {}

covers["course-devops-50-projects.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#080308"/><stop offset="100%" stop-color="#0d0602"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="28%" cy="55%" r="60%"><stop offset="0%" stop-color="rgba(232,65,24,0.28)"/><stop offset="100%" stop-color="rgba(232,65,24,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.05)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <text x="-30" y="400" font-family="Arial Black,sans-serif" font-size="430" font-weight="900" fill="rgba(232,65,24,0.05)">50</text>
  <rect x="0" y="0" width="600" height="4" fill="url(#og)"/>
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="352" y="10" width="232" height="22" rx="11" fill="rgba(157,207,64,0.12)" stroke="rgba(157,207,64,0.38)" stroke-width="1"/>
  <text x="468" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#9dcf40" text-anchor="middle">&#x2713; INCLUDED IN MEMBERSHIP</text>
  <text x="28" y="108" font-family="Arial,sans-serif" font-size="15" font-weight="700" fill="#e84118" letter-spacing="8">DEVOPS</text>
  <text x="22" y="280" font-family="Arial Black,sans-serif" font-size="210" font-weight="900" fill="#ffffff" letter-spacing="-8">50</text>
  <text x="28" y="340" font-family="Arial Black,sans-serif" font-size="58" font-weight="900" fill="url(#og)" letter-spacing="3">PROJECTS</text>
  <line x1="306" y1="10" x2="306" y2="385" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  <rect x="314" y="48" width="270" height="34" rx="8" fill="rgba(36,150,237,0.14)" stroke="rgba(36,150,237,0.38)" stroke-width="1"/>
  <text x="354" y="70" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#2496ED">Docker</text>
  <rect x="314" y="88" width="270" height="34" rx="8" fill="rgba(50,108,229,0.14)" stroke="rgba(50,108,229,0.38)" stroke-width="1"/>
  <text x="354" y="110" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#326CE5">Kubernetes</text>
  <rect x="314" y="128" width="270" height="34" rx="8" fill="rgba(255,153,0,0.14)" stroke="rgba(255,153,0,0.38)" stroke-width="1"/>
  <text x="354" y="150" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#FF9900">AWS Cloud</text>
  <rect x="314" y="168" width="270" height="34" rx="8" fill="rgba(0,120,212,0.14)" stroke="rgba(0,120,212,0.38)" stroke-width="1"/>
  <text x="354" y="190" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#0078D4">Azure</text>
  <rect x="314" y="208" width="270" height="34" rx="8" fill="rgba(66,133,244,0.14)" stroke="rgba(66,133,244,0.38)" stroke-width="1"/>
  <text x="354" y="230" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#4285F4">GCP</text>
  <rect x="314" y="248" width="270" height="34" rx="8" fill="rgba(123,66,188,0.14)" stroke="rgba(123,66,188,0.38)" stroke-width="1"/>
  <text x="354" y="270" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#7B42BC">Terraform</text>
  <rect x="314" y="288" width="270" height="34" rx="8" fill="rgba(238,0,0,0.12)" stroke="rgba(238,0,0,0.32)" stroke-width="1"/>
  <text x="354" y="310" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#EE4444">Ansible</text>
  <rect x="314" y="328" width="270" height="34" rx="8" fill="rgba(32,136,255,0.14)" stroke="rgba(32,136,255,0.38)" stroke-width="1"/>
  <text x="354" y="350" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#2088FF">GitHub Actions</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-devops-production-grade.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#030d18"/><stop offset="100%" stop-color="#020810"/></linearGradient>
    <linearGradient id="bl" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#0ea5e9"/><stop offset="100%" stop-color="#38bdf8"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="40%" cy="50%" r="65%"><stop offset="0%" stop-color="rgba(14,165,233,0.24)"/><stop offset="100%" stop-color="rgba(14,165,233,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.045)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#bl)"/>
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="400" y="10" width="184" height="22" rx="11" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.35)" stroke-width="1"/>
  <text x="492" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#9dcf40" text-anchor="middle">JOB READY</text>
  <text x="28" y="96" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#0ea5e9" letter-spacing="5">PRODUCTION GRADE</text>
  <text x="28" y="202" font-family="Arial Black,sans-serif" font-size="112" font-weight="900" fill="#ffffff" letter-spacing="-3">DevOps</text>
  <text x="28" y="276" font-family="Arial Black,sans-serif" font-size="74" font-weight="900" fill="url(#bl)" letter-spacing="-1">Project</text>
  <rect x="28" y="298" width="56" height="54" rx="8" fill="rgba(14,165,233,0.14)" stroke="rgba(14,165,233,0.4)" stroke-width="1"/>
  <text x="56" y="319" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#38bdf8" text-anchor="middle">GIT</text>
  <text x="56" y="336" font-family="Arial,sans-serif" font-size="8" fill="#475569" text-anchor="middle">Source</text>
  <text x="88" y="326" font-family="Arial,sans-serif" font-size="16" fill="#0ea5e9">&#8594;</text>
  <rect x="100" y="298" width="56" height="54" rx="8" fill="rgba(14,165,233,0.14)" stroke="rgba(14,165,233,0.4)" stroke-width="1"/>
  <text x="128" y="319" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#38bdf8" text-anchor="middle">CI/CD</text>
  <text x="128" y="336" font-family="Arial,sans-serif" font-size="8" fill="#475569" text-anchor="middle">Build</text>
  <text x="160" y="326" font-family="Arial,sans-serif" font-size="16" fill="#0ea5e9">&#8594;</text>
  <rect x="172" y="298" width="56" height="54" rx="8" fill="rgba(14,165,233,0.14)" stroke="rgba(14,165,233,0.4)" stroke-width="1"/>
  <text x="200" y="319" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#38bdf8" text-anchor="middle">TEST</text>
  <text x="200" y="336" font-family="Arial,sans-serif" font-size="8" fill="#475569" text-anchor="middle">QA</text>
  <text x="232" y="326" font-family="Arial,sans-serif" font-size="16" fill="#9dcf40">&#8594;</text>
  <rect x="244" y="298" width="56" height="54" rx="8" fill="rgba(157,207,64,0.12)" stroke="rgba(157,207,64,0.4)" stroke-width="1"/>
  <text x="272" y="319" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#9dcf40" text-anchor="middle">DEPLOY</text>
  <text x="272" y="336" font-family="Arial,sans-serif" font-size="8" fill="#475569" text-anchor="middle">K8s</text>
  <line x1="312" y1="10" x2="312" y2="385" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  <text x="322" y="70" font-family="Arial,sans-serif" font-size="11" font-weight="700" fill="#0ea5e9">TOOLS</text>
  <rect x="322" y="78" width="262" height="30" rx="7" fill="rgba(14,165,233,0.1)" stroke="rgba(14,165,233,0.28)" stroke-width="1"/>
  <text x="342" y="97" font-family="Arial,sans-serif" font-size="11" fill="#94a3b8">Docker &#183; Kubernetes</text>
  <rect x="322" y="114" width="262" height="30" rx="7" fill="rgba(14,165,233,0.1)" stroke="rgba(14,165,233,0.28)" stroke-width="1"/>
  <text x="342" y="133" font-family="Arial,sans-serif" font-size="11" fill="#94a3b8">AWS &#183; GitOps</text>
  <rect x="322" y="150" width="262" height="30" rx="7" fill="rgba(14,165,233,0.1)" stroke="rgba(14,165,233,0.28)" stroke-width="1"/>
  <text x="342" y="169" font-family="Arial,sans-serif" font-size="11" fill="#94a3b8">Jenkins &#183; Helm</text>
  <rect x="322" y="186" width="262" height="30" rx="7" fill="rgba(14,165,233,0.1)" stroke="rgba(14,165,233,0.28)" stroke-width="1"/>
  <text x="342" y="205" font-family="Arial,sans-serif" font-size="11" fill="#94a3b8">Terraform &#183; Ansible</text>
  <rect x="322" y="222" width="262" height="30" rx="7" fill="rgba(14,165,233,0.1)" stroke="rgba(14,165,233,0.28)" stroke-width="1"/>
  <text x="342" y="241" font-family="Arial,sans-serif" font-size="11" fill="#94a3b8">GitHub Actions &#183; ArgoCD</text>
  <rect x="322" y="258" width="262" height="30" rx="7" fill="rgba(14,165,233,0.1)" stroke="rgba(14,165,233,0.28)" stroke-width="1"/>
  <text x="342" y="277" font-family="Arial,sans-serif" font-size="11" fill="#94a3b8">Monitoring &#183; Logging</text>
  <rect x="322" y="298" width="262" height="54" rx="10" fill="rgba(14,165,233,0.12)" stroke="rgba(14,165,233,0.35)" stroke-width="1"/>
  <text x="453" y="320" font-family="Arial Black,sans-serif" font-size="13" font-weight="900" fill="#0ea5e9" text-anchor="middle">REAL PROJECT</text>
  <text x="453" y="340" font-family="Arial,sans-serif" font-size="10" fill="#64748b" text-anchor="middle">Production-grade &#183; Job Ready</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-mlops-mastery.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#0a0318"/><stop offset="100%" stop-color="#08020f"/></linearGradient>
    <linearGradient id="pu" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#8b5cf6"/><stop offset="100%" stop-color="#a78bfa"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="50%" cy="45%" r="65%"><stop offset="0%" stop-color="rgba(139,92,246,0.26)"/><stop offset="100%" stop-color="rgba(139,92,246,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#pu)"/>
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="380" y="10" width="204" height="22" rx="11" fill="rgba(139,92,246,0.12)" stroke="rgba(139,92,246,0.4)" stroke-width="1"/>
  <text x="482" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#a78bfa" text-anchor="middle">PRODUCTION GRADE</text>
  <text x="300" y="98" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#8b5cf6" letter-spacing="6" text-anchor="middle">PRODUCTION</text>
  <text x="300" y="208" font-family="Arial Black,sans-serif" font-size="130" font-weight="900" fill="#ffffff" letter-spacing="-4" text-anchor="middle">MLOps</text>
  <text x="300" y="278" font-family="Arial Black,sans-serif" font-size="68" font-weight="900" fill="url(#pu)" letter-spacing="3" text-anchor="middle">MASTERY</text>
  <rect x="40" y="300" width="120" height="50" rx="10" fill="rgba(139,92,246,0.14)" stroke="rgba(139,92,246,0.4)" stroke-width="1"/>
  <text x="100" y="321" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#a78bfa" text-anchor="middle">DATA</text>
  <text x="100" y="338" font-family="Arial,sans-serif" font-size="9" fill="#64748b" text-anchor="middle">Ingestion</text>
  <text x="164" y="330" font-family="Arial,sans-serif" font-size="18" fill="#475569" text-anchor="middle">&#8594;</text>
  <rect x="174" y="300" width="120" height="50" rx="10" fill="rgba(36,150,237,0.14)" stroke="rgba(36,150,237,0.4)" stroke-width="1"/>
  <text x="234" y="321" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#2496ED" text-anchor="middle">DOCKER</text>
  <text x="234" y="338" font-family="Arial,sans-serif" font-size="9" fill="#64748b" text-anchor="middle">Container</text>
  <text x="298" y="330" font-family="Arial,sans-serif" font-size="18" fill="#475569" text-anchor="middle">&#8594;</text>
  <rect x="308" y="300" width="120" height="50" rx="10" fill="rgba(255,153,0,0.12)" stroke="rgba(255,153,0,0.35)" stroke-width="1"/>
  <text x="368" y="321" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#FF9900" text-anchor="middle">EKS</text>
  <text x="368" y="338" font-family="Arial,sans-serif" font-size="9" fill="#64748b" text-anchor="middle">AWS K8s</text>
  <text x="432" y="330" font-family="Arial,sans-serif" font-size="18" fill="#475569" text-anchor="middle">&#8594;</text>
  <rect x="442" y="300" width="120" height="50" rx="10" fill="rgba(239,68,68,0.12)" stroke="rgba(239,68,68,0.35)" stroke-width="1"/>
  <text x="502" y="321" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#f87171" text-anchor="middle">ArgoCD</text>
  <text x="502" y="338" font-family="Arial,sans-serif" font-size="9" fill="#64748b" text-anchor="middle">GitOps</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-openshift-atlas.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#0d0303"/><stop offset="100%" stop-color="#080606"/></linearGradient>
    <linearGradient id="rd" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#cc0000"/><stop offset="100%" stop-color="#ee2222"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="35%" cy="50%" r="60%"><stop offset="0%" stop-color="rgba(204,0,0,0.26)"/><stop offset="100%" stop-color="rgba(204,0,0,0)"/></radialGradient>
    <radialGradient id="gr" cx="78%" cy="50%" r="40%"><stop offset="0%" stop-color="rgba(204,0,0,0.12)"/><stop offset="100%" stop-color="rgba(204,0,0,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <rect width="600" height="400" fill="url(#gr)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#rd)"/>
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="374" y="10" width="210" height="22" rx="11" fill="rgba(204,0,0,0.1)" stroke="rgba(204,0,0,0.38)" stroke-width="1"/>
  <text x="479" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#cc0000" text-anchor="middle">WEEKLY UPDATES</text>
  <!-- K8s wheel right side - large decorative -->
  <circle cx="490" cy="200" r="155" fill="none" stroke="rgba(204,0,0,0.07)" stroke-width="2"/>
  <circle cx="490" cy="200" r="115" fill="none" stroke="rgba(204,0,0,0.1)" stroke-width="2"/>
  <circle cx="490" cy="200" r="75" fill="none" stroke="rgba(204,0,0,0.14)" stroke-width="2"/>
  <circle cx="490" cy="200" r="35" fill="rgba(204,0,0,0.18)" stroke="rgba(204,0,0,0.5)" stroke-width="2"/>
  <text x="490" y="208" font-family="Arial Black,sans-serif" font-size="18" fill="#cc0000" text-anchor="middle">OCP</text>
  <line x1="490" y1="45" x2="490" y2="165" stroke="rgba(204,0,0,0.3)" stroke-width="2"/>
  <line x1="490" y1="235" x2="490" y2="355" stroke="rgba(204,0,0,0.3)" stroke-width="2"/>
  <line x1="335" y1="200" x2="455" y2="200" stroke="rgba(204,0,0,0.3)" stroke-width="2"/>
  <line x1="525" y1="200" x2="645" y2="200" stroke="rgba(204,0,0,0.3)" stroke-width="2"/>
  <line x1="357" y1="78" x2="415" y2="165" stroke="rgba(204,0,0,0.22)" stroke-width="2"/>
  <line x1="565" y1="78" x2="507" y2="165" stroke="rgba(204,0,0,0.22)" stroke-width="2"/>
  <line x1="357" y1="322" x2="415" y2="235" stroke="rgba(204,0,0,0.22)" stroke-width="2"/>
  <line x1="565" y1="322" x2="507" y2="235" stroke="rgba(204,0,0,0.22)" stroke-width="2"/>
  <!-- Left: main title -->
  <text x="28" y="96" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#cc0000" letter-spacing="5">THE COMPLETE</text>
  <text x="28" y="204" font-family="Arial Black,sans-serif" font-size="106" font-weight="900" fill="#ffffff" letter-spacing="-3">OpenShift</text>
  <text x="28" y="278" font-family="Arial Black,sans-serif" font-size="72" font-weight="900" fill="url(#rd)" letter-spacing="5">ATLAS</text>
  <!-- Feature chips bottom left -->
  <rect x="28" y="300" width="100" height="28" rx="7" fill="rgba(204,0,0,0.12)" stroke="rgba(204,0,0,0.35)" stroke-width="1"/>
  <text x="78" y="318" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#cc0000" text-anchor="middle">Enterprise K8s</text>
  <rect x="136" y="300" width="80" height="28" rx="7" fill="rgba(204,0,0,0.12)" stroke="rgba(204,0,0,0.35)" stroke-width="1"/>
  <text x="176" y="318" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#cc0000" text-anchor="middle">OCP 4.x</text>
  <rect x="224" y="300" width="76" height="28" rx="7" fill="rgba(204,0,0,0.12)" stroke="rgba(204,0,0,0.35)" stroke-width="1"/>
  <text x="262" y="318" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#cc0000" text-anchor="middle">Operators</text>
  <rect x="28" y="338" width="90" height="28" rx="7" fill="rgba(204,0,0,0.12)" stroke="rgba(204,0,0,0.35)" stroke-width="1"/>
  <text x="73" y="356" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#cc0000" text-anchor="middle">Security</text>
  <rect x="126" y="338" width="90" height="28" rx="7" fill="rgba(204,0,0,0.12)" stroke="rgba(204,0,0,0.35)" stroke-width="1"/>
  <text x="171" y="356" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#cc0000" text-anchor="middle">Networking</text>
  <rect x="224" y="338" width="76" height="28" rx="7" fill="rgba(204,0,0,0.12)" stroke="rgba(204,0,0,0.35)" stroke-width="1"/>
  <text x="262" y="356" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#cc0000" text-anchor="middle">Storage</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-kubernetes-batch04.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#020d1f"/><stop offset="100%" stop-color="#030a16"/></linearGradient>
    <linearGradient id="kb" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#326CE5"/><stop offset="100%" stop-color="#4d87f5"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="70%" cy="48%" r="55%"><stop offset="0%" stop-color="rgba(50,108,229,0.24)"/><stop offset="100%" stop-color="rgba(50,108,229,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#kb)"/>
  <!-- K8s wheel large right -->
  <circle cx="470" cy="190" r="150" fill="none" stroke="rgba(50,108,229,0.08)" stroke-width="2"/>
  <circle cx="470" cy="190" r="108" fill="none" stroke="rgba(50,108,229,0.12)" stroke-width="2"/>
  <circle cx="470" cy="190" r="66" fill="none" stroke="rgba(50,108,229,0.18)" stroke-width="2"/>
  <circle cx="470" cy="190" r="28" fill="rgba(50,108,229,0.22)" stroke="rgba(50,108,229,0.55)" stroke-width="2"/>
  <text x="470" y="198" font-family="Arial Black,sans-serif" font-size="14" fill="#4d87f5" text-anchor="middle">K8s</text>
  <line x1="470" y1="40" x2="470" y2="162" stroke="rgba(50,108,229,0.32)" stroke-width="2"/>
  <line x1="470" y1="218" x2="470" y2="340" stroke="rgba(50,108,229,0.32)" stroke-width="2"/>
  <line x1="320" y1="190" x2="442" y2="190" stroke="rgba(50,108,229,0.32)" stroke-width="2"/>
  <line x1="498" y1="190" x2="620" y2="190" stroke="rgba(50,108,229,0.32)" stroke-width="2"/>
  <line x1="340" y1="60" x2="406" y2="148" stroke="rgba(50,108,229,0.22)" stroke-width="2"/>
  <line x1="600" y1="60" x2="534" y2="148" stroke="rgba(50,108,229,0.22)" stroke-width="2"/>
  <line x1="340" y1="320" x2="406" y2="232" stroke="rgba(50,108,229,0.22)" stroke-width="2"/>
  <line x1="600" y1="320" x2="534" y2="232" stroke="rgba(50,108,229,0.22)" stroke-width="2"/>
  <!-- TIF brand -->
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <!-- BATCH 04 badge -->
  <rect x="362" y="10" width="222" height="22" rx="11" fill="rgba(50,108,229,0.15)" stroke="rgba(50,108,229,0.48)" stroke-width="1"/>
  <text x="473" y="25" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#4d87f5" text-anchor="middle" letter-spacing="1">BATCH 04 &#183; WEEKEND</text>
  <!-- Main title left -->
  <text x="28" y="96" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#326CE5" letter-spacing="4">KUBERNETES</text>
  <text x="28" y="192" font-family="Arial Black,sans-serif" font-size="100" font-weight="900" fill="#ffffff" letter-spacing="-2">K8s</text>
  <text x="28" y="258" font-family="Arial Black,sans-serif" font-size="50" font-weight="900" fill="url(#kb)" letter-spacing="1">HANDS-ON</text>
  <text x="28" y="294" font-family="Arial Black,sans-serif" font-size="32" font-weight="900" fill="#475569" letter-spacing="2">ULTIMATE</text>
  <!-- Date tag -->
  <rect x="28" y="314" width="260" height="36" rx="8" fill="rgba(50,108,229,0.1)" stroke="rgba(50,108,229,0.3)" stroke-width="1"/>
  <text x="158" y="337" font-family="Arial,sans-serif" font-size="11" font-weight="700" fill="#4d87f5" text-anchor="middle">Nov 22, 23, 29, 30 &#183; Beginners Welcome</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-devops-warrior.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#080508"/><stop offset="100%" stop-color="#0d0905"/></linearGradient>
    <linearGradient id="gd" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#fbbf24"/><stop offset="50%" stop-color="#f59e0b"/><stop offset="100%" stop-color="#d97706"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="72%" cy="45%" r="55%"><stop offset="0%" stop-color="rgba(251,191,36,0.2)"/><stop offset="100%" stop-color="rgba(251,191,36,0)"/></radialGradient>
    <radialGradient id="gl2" cx="20%" cy="55%" r="45%"><stop offset="0%" stop-color="rgba(232,65,24,0.18)"/><stop offset="100%" stop-color="rgba(232,65,24,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <rect width="600" height="400" fill="url(#gl2)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#gd)"/>
  <!-- Large shield right side -->
  <path d="M 480 30 L 580 62 L 580 190 C 580 270 530 320 480 350 C 430 320 380 270 380 190 L 380 62 Z" fill="rgba(251,191,36,0.06)" stroke="rgba(251,191,36,0.18)" stroke-width="1.5"/>
  <path d="M 480 54 L 558 80 L 558 190 C 558 258 518 302 480 328 C 442 302 402 258 402 190 L 402 80 Z" fill="rgba(251,191,36,0.06)" stroke="rgba(251,191,36,0.1)" stroke-width="1"/>
  <path d="M 480 78 L 536 98 L 536 190 C 536 246 506 282 480 306 C 454 282 424 246 424 190 L 424 98 Z" fill="rgba(251,191,36,0.08)" stroke="rgba(251,191,36,0.14)" stroke-width="1"/>
  <text x="480" y="210" font-family="Arial,sans-serif" font-size="60" fill="rgba(251,191,36,0.18)" text-anchor="middle">&#9876;</text>
  <!-- TIF brand -->
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="386" y="10" width="198" height="22" rx="11" fill="rgba(251,191,36,0.1)" stroke="rgba(251,191,36,0.4)" stroke-width="1"/>
  <text x="485" y="25" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#fbbf24" text-anchor="middle">FULL COURSE</text>
  <!-- Main title -->
  <text x="28" y="98" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#fbbf24" letter-spacing="5">COMPLETE</text>
  <text x="28" y="210" font-family="Arial Black,sans-serif" font-size="118" font-weight="900" fill="#ffffff" letter-spacing="-3">DevOps</text>
  <text x="28" y="286" font-family="Arial Black,sans-serif" font-size="76" font-weight="900" fill="url(#gd)" letter-spacing="2">WARRIOR</text>
  <!-- Tool chips bottom -->
  <rect x="28" y="308" width="72" height="28" rx="7" fill="rgba(251,191,36,0.1)" stroke="rgba(251,191,36,0.32)" stroke-width="1"/>
  <text x="64" y="326" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#fbbf24" text-anchor="middle">Docker</text>
  <rect x="108" y="308" width="72" height="28" rx="7" fill="rgba(251,191,36,0.1)" stroke="rgba(251,191,36,0.32)" stroke-width="1"/>
  <text x="144" y="326" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#fbbf24" text-anchor="middle">K8s</text>
  <rect x="188" y="308" width="72" height="28" rx="7" fill="rgba(251,191,36,0.1)" stroke="rgba(251,191,36,0.32)" stroke-width="1"/>
  <text x="224" y="326" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#fbbf24" text-anchor="middle">AWS</text>
  <rect x="28" y="344" width="80" height="28" rx="7" fill="rgba(251,191,36,0.1)" stroke="rgba(251,191,36,0.32)" stroke-width="1"/>
  <text x="68" y="362" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#fbbf24" text-anchor="middle">Terraform</text>
  <rect x="116" y="344" width="72" height="28" rx="7" fill="rgba(251,191,36,0.1)" stroke="rgba(251,191,36,0.32)" stroke-width="1"/>
  <text x="152" y="362" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#fbbf24" text-anchor="middle">Ansible</text>
  <rect x="196" y="344" width="72" height="28" rx="7" fill="rgba(251,191,36,0.1)" stroke="rgba(251,191,36,0.32)" stroke-width="1"/>
  <text x="232" y="362" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#fbbf24" text-anchor="middle">Jenkins</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-linux-admin.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#020e04"/><stop offset="100%" stop-color="#040a04"/></linearGradient>
    <linearGradient id="gr" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#22c55e"/><stop offset="100%" stop-color="#4ade80"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="30%" cy="50%" r="60%"><stop offset="0%" stop-color="rgba(34,197,94,0.22)"/><stop offset="100%" stop-color="rgba(34,197,94,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#gr)"/>
  <!-- TIF brand -->
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="376" y="10" width="208" height="22" rx="11" fill="rgba(34,197,94,0.1)" stroke="rgba(34,197,94,0.4)" stroke-width="1"/>
  <text x="480" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#22c55e" text-anchor="middle">OFFLINE CLASSES</text>
  <!-- Main title left -->
  <text x="28" y="96" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#22c55e" letter-spacing="5">SERVER ADMIN</text>
  <text x="28" y="200" font-family="Arial Black,sans-serif" font-size="122" font-weight="900" fill="#ffffff" letter-spacing="-3">Linux</text>
  <text x="28" y="272" font-family="Arial Black,sans-serif" font-size="52" font-weight="900" fill="url(#gr)" letter-spacing="2">ADMINISTRATION</text>
  <!-- Feature tags -->
  <rect x="28" y="296" width="82" height="28" rx="7" fill="rgba(34,197,94,0.1)" stroke="rgba(34,197,94,0.35)" stroke-width="1"/>
  <text x="69" y="314" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#22c55e" text-anchor="middle">Shell Scripting</text>
  <rect x="118" y="296" width="82" height="28" rx="7" fill="rgba(34,197,94,0.1)" stroke="rgba(34,197,94,0.35)" stroke-width="1"/>
  <text x="159" y="314" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#22c55e" text-anchor="middle">Networking</text>
  <rect x="208" y="296" width="82" height="28" rx="7" fill="rgba(34,197,94,0.1)" stroke="rgba(34,197,94,0.35)" stroke-width="1"/>
  <text x="249" y="314" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#22c55e" text-anchor="middle">Processes</text>
  <rect x="28" y="332" width="90" height="28" rx="7" fill="rgba(34,197,94,0.1)" stroke="rgba(34,197,94,0.35)" stroke-width="1"/>
  <text x="73" y="350" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#22c55e" text-anchor="middle">User Mgmt</text>
  <rect x="126" y="332" width="90" height="28" rx="7" fill="rgba(34,197,94,0.1)" stroke="rgba(34,197,94,0.35)" stroke-width="1"/>
  <text x="171" y="350" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#22c55e" text-anchor="middle">File Systems</text>
  <rect x="224" y="332" width="62" height="28" rx="7" fill="rgba(34,197,94,0.1)" stroke="rgba(34,197,94,0.35)" stroke-width="1"/>
  <text x="255" y="350" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#22c55e" text-anchor="middle">Cron</text>
  <!-- Right: Terminal mockup fills right side -->
  <line x1="320" y1="10" x2="320" y2="385" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  <rect x="330" y="46" width="254" height="300" rx="10" fill="rgba(0,0,0,0.55)" stroke="rgba(34,197,94,0.22)" stroke-width="1"/>
  <rect x="330" y="46" width="254" height="26" rx="8" fill="rgba(34,197,94,0.08)"/>
  <circle cx="350" cy="59" r="5" fill="rgba(232,65,24,0.65)"/>
  <circle cx="367" cy="59" r="5" fill="rgba(234,179,8,0.65)"/>
  <circle cx="384" cy="59" r="5" fill="rgba(34,197,94,0.65)"/>
  <text x="440" y="63" font-family="Courier New,monospace" font-size="9" fill="#475569" text-anchor="middle">root@server-01:~</text>
  <text x="344" y="94" font-family="Courier New,monospace" font-size="10" fill="#22c55e">$ systemctl status nginx</text>
  <text x="344" y="112" font-family="Courier New,monospace" font-size="9" fill="#4ade80">&#9679; nginx &#8211; active (running)</text>
  <text x="344" y="130" font-family="Courier New,monospace" font-size="10" fill="#22c55e">$ df -h</text>
  <text x="344" y="148" font-family="Courier New,monospace" font-size="9" fill="#475569">/dev/sda1  50G  12G  76%</text>
  <text x="344" y="166" font-family="Courier New,monospace" font-size="10" fill="#22c55e">$ top</text>
  <text x="344" y="184" font-family="Courier New,monospace" font-size="9" fill="#475569">Cpu: 4.2% us  Mem: 8G used</text>
  <text x="344" y="202" font-family="Courier New,monospace" font-size="10" fill="#22c55e">$ netstat -tulnp</text>
  <text x="344" y="220" font-family="Courier New,monospace" font-size="9" fill="#475569">tcp 0.0.0.0:80  LISTEN</text>
  <text x="344" y="238" font-family="Courier New,monospace" font-size="10" fill="#22c55e">$ crontab -l</text>
  <text x="344" y="256" font-family="Courier New,monospace" font-size="9" fill="#475569">0 2 * * * /backup.sh</text>
  <text x="344" y="274" font-family="Courier New,monospace" font-size="10" fill="#22c55e">$ useradd -m devadmin</text>
  <text x="344" y="292" font-family="Courier New,monospace" font-size="10" fill="#22c55e">$ chmod 750 /opt/app</text>
  <text x="344" y="310" font-family="Courier New,monospace" font-size="10" fill="#22c55e">$ journalctl -xe</text>
  <text x="344" y="328" font-family="Courier New,monospace" font-size="9" fill="#475569">Mar 10 nginx[1234]: started</text>
  <text x="344" y="346" font-family="Courier New,monospace" font-size="10" fill="#22c55e">$ _</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-devops-interview.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#070711"/><stop offset="100%" stop-color="#090915"/></linearGradient>
    <linearGradient id="tl" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#06b6d4"/><stop offset="100%" stop-color="#22d3ee"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="65%" cy="40%" r="58%"><stop offset="0%" stop-color="rgba(6,182,212,0.2)"/><stop offset="100%" stop-color="rgba(6,182,212,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#tl)"/>
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="390" y="10" width="194" height="22" rx="11" fill="rgba(232,65,24,0.1)" stroke="rgba(232,65,24,0.4)" stroke-width="1"/>
  <text x="487" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#e84118" text-anchor="middle">IN TELUGU</text>
  <!-- Main title left -->
  <text x="28" y="96" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#06b6d4" letter-spacing="5">TELUGU DEVOPS</text>
  <text x="28" y="190" font-family="Arial Black,sans-serif" font-size="100" font-weight="900" fill="#ffffff" letter-spacing="-2">Interview</text>
  <text x="28" y="256" font-family="Arial Black,sans-serif" font-size="56" font-weight="900" fill="url(#tl)" letter-spacing="2">MASTERY</text>
  <text x="28" y="298" font-family="Arial Black,sans-serif" font-size="40" font-weight="900" fill="#334155" letter-spacing="4">GUIDE</text>
  <!-- Feature pills -->
  <rect x="28" y="318" width="80" height="28" rx="7" fill="rgba(6,182,212,0.1)" stroke="rgba(6,182,212,0.32)" stroke-width="1"/>
  <text x="68" y="336" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#22d3ee" text-anchor="middle">50+ Q&#38;A</text>
  <rect x="116" y="318" width="90" height="28" rx="7" fill="rgba(6,182,212,0.1)" stroke="rgba(6,182,212,0.32)" stroke-width="1"/>
  <text x="161" y="336" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#22d3ee" text-anchor="middle">Real Scenarios</text>
  <rect x="214" y="318" width="80" height="28" rx="7" fill="rgba(6,182,212,0.1)" stroke="rgba(6,182,212,0.32)" stroke-width="1"/>
  <text x="254" y="336" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#22d3ee" text-anchor="middle">PDF Notes</text>
  <!-- Right: large checklist panel -->
  <line x1="328" y1="10" x2="328" y2="385" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  <rect x="338" y="46" width="246" height="306" rx="12" fill="rgba(6,182,212,0.05)" stroke="rgba(6,182,212,0.16)" stroke-width="1"/>
  <text x="461" y="72" font-family="Arial,sans-serif" font-size="11" font-weight="700" fill="#06b6d4" text-anchor="middle">TOPICS COVERED</text>
  <line x1="350" y1="80" x2="572" y2="80" stroke="rgba(6,182,212,0.15)" stroke-width="1"/>
  <text x="355" y="102" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  Docker Architecture</text>
  <text x="355" y="124" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  Kubernetes Concepts</text>
  <text x="355" y="146" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  CI/CD Pipelines</text>
  <text x="355" y="168" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  Terraform &#38; IaC</text>
  <text x="355" y="190" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  Ansible Playbooks</text>
  <text x="355" y="212" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  AWS Services</text>
  <text x="355" y="234" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  Linux Commands</text>
  <text x="355" y="256" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  GitHub Actions</text>
  <text x="355" y="278" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  Jenkins Pipelines</text>
  <text x="355" y="300" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  Monitoring &#38; Logs</text>
  <text x="355" y="322" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  Helm Charts</text>
  <text x="355" y="344" font-family="Arial,sans-serif" font-size="11" fill="#22d3ee">&#10003;  Security &#38; RBAC</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

for fname, svg in covers.items():
    path = os.path.join(out, fname)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Written: {fname}")

print("Done.")
