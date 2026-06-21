import os

out = r"C:\Users\DhananjaiahMaroju\Downloads\TIF\covers"

covers = {}

covers["course-ansible-offline.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#020802"/><stop offset="100%" stop-color="#050d05"/></linearGradient>
    <linearGradient id="gr" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#9dcf40"/><stop offset="100%" stop-color="#b8e05a"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="30%" cy="50%" r="60%"><stop offset="0%" stop-color="rgba(157,207,64,0.2)"/><stop offset="100%" stop-color="rgba(157,207,64,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <text x="-20" y="380" font-family="Arial Black,sans-serif" font-size="380" font-weight="900" fill="rgba(157,207,64,0.04)">A</text>
  <rect x="0" y="0" width="600" height="4" fill="url(#gr)"/>
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="376" y="10" width="208" height="22" rx="11" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.4)" stroke-width="1"/>
  <text x="480" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#9dcf40" text-anchor="middle">OFFLINE CLASSES</text>
  <text x="28" y="94" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#9dcf40" letter-spacing="5">AUTOMATION</text>
  <text x="28" y="202" font-family="Arial Black,sans-serif" font-size="118" font-weight="900" fill="#ffffff" letter-spacing="-3">Ansible</text>
  <text x="28" y="268" font-family="Arial Black,sans-serif" font-size="50" font-weight="900" fill="url(#gr)" letter-spacing="2">OFFLINE CLASSES</text>
  <text x="28" y="308" font-family="Arial Black,sans-serif" font-size="36" font-weight="900" fill="#334155" letter-spacing="4">JOB READY</text>
  <rect x="28" y="328" width="80" height="28" rx="7" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.35)" stroke-width="1"/>
  <text x="68" y="346" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#9dcf40" text-anchor="middle">Playbooks</text>
  <rect x="116" y="328" width="80" height="28" rx="7" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.35)" stroke-width="1"/>
  <text x="156" y="346" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#9dcf40" text-anchor="middle">Roles</text>
  <rect x="204" y="328" width="80" height="28" rx="7" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.35)" stroke-width="1"/>
  <text x="244" y="346" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#9dcf40" text-anchor="middle">Inventory</text>
  <rect x="292" y="328" width="80" height="28" rx="7" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.35)" stroke-width="1"/>
  <text x="332" y="346" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#9dcf40" text-anchor="middle">Vault</text>
  <line x1="432" y1="10" x2="432" y2="385" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  <rect x="444" y="46" width="140" height="300" rx="10" fill="rgba(0,0,0,0.45)" stroke="rgba(157,207,64,0.18)" stroke-width="1"/>
  <rect x="444" y="46" width="140" height="24" rx="8" fill="rgba(157,207,64,0.08)"/>
  <circle cx="460" cy="58" r="4" fill="rgba(232,65,24,0.6)"/>
  <circle cx="474" cy="58" r="4" fill="rgba(234,179,8,0.6)"/>
  <circle cx="488" cy="58" r="4" fill="rgba(157,207,64,0.6)"/>
  <text x="514" y="62" font-family="Courier New,monospace" font-size="8" fill="#475569" text-anchor="middle">playbook.yml</text>
  <text x="452" y="90" font-family="Courier New,monospace" font-size="9" fill="#9dcf40">- hosts: all</text>
  <text x="452" y="108" font-family="Courier New,monospace" font-size="9" fill="#94a3b8">  tasks:</text>
  <text x="452" y="126" font-family="Courier New,monospace" font-size="9" fill="#94a3b8">  - name: Install</text>
  <text x="452" y="144" font-family="Courier New,monospace" font-size="9" fill="#9dcf40">    yum:</text>
  <text x="452" y="162" font-family="Courier New,monospace" font-size="9" fill="#64748b">      name: nginx</text>
  <text x="452" y="180" font-family="Courier New,monospace" font-size="9" fill="#64748b">      state: present</text>
  <text x="452" y="198" font-family="Courier New,monospace" font-size="9" fill="#9dcf40">  - name: Start</text>
  <text x="452" y="216" font-family="Courier New,monospace" font-size="9" fill="#9dcf40">    service:</text>
  <text x="452" y="234" font-family="Courier New,monospace" font-size="9" fill="#64748b">      name: nginx</text>
  <text x="452" y="252" font-family="Courier New,monospace" font-size="9" fill="#64748b">      state: started</text>
  <text x="452" y="270" font-family="Courier New,monospace" font-size="9" fill="#9dcf40">  - name: Copy cfg</text>
  <text x="452" y="288" font-family="Courier New,monospace" font-size="9" fill="#9dcf40">    template:</text>
  <text x="452" y="306" font-family="Courier New,monospace" font-size="9" fill="#64748b">      src: nginx.j2</text>
  <text x="452" y="324" font-family="Courier New,monospace" font-size="9" fill="#64748b">      dest: /etc/nginx</text>
  <text x="452" y="342" font-family="Courier New,monospace" font-size="9" fill="#9dcf40">&#35; IN TELUGU</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-github-actions-telugu.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#080608"/><stop offset="100%" stop-color="#0a0808"/></linearGradient>
    <linearGradient id="or" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#f97316"/><stop offset="100%" stop-color="#fb923c"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="35%" cy="50%" r="60%"><stop offset="0%" stop-color="rgba(249,115,22,0.22)"/><stop offset="100%" stop-color="rgba(249,115,22,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <text x="-60" y="350" font-family="Arial Black,sans-serif" font-size="340" font-weight="900" fill="rgba(249,115,22,0.04)">GH</text>
  <rect x="0" y="0" width="600" height="4" fill="url(#or)"/>
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="340" y="10" width="244" height="22" rx="11" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.38)" stroke-width="1"/>
  <text x="462" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#9dcf40" text-anchor="middle">&#x2713; MEMBERSHIP ONLY</text>
  <text x="28" y="94" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#f97316" letter-spacing="5">CI/CD AUTOMATION</text>
  <text x="28" y="188" font-family="Arial Black,sans-serif" font-size="96" font-weight="900" fill="#ffffff" letter-spacing="-2">GitHub</text>
  <text x="28" y="268" font-family="Arial Black,sans-serif" font-size="76" font-weight="900" fill="url(#or)" letter-spacing="-1">Actions</text>
  <text x="28" y="316" font-family="Arial Black,sans-serif" font-size="40" font-weight="900" fill="#334155" letter-spacing="4">IN TELUGU</text>
  <rect x="28" y="338" width="84" height="28" rx="7" fill="rgba(249,115,22,0.1)" stroke="rgba(249,115,22,0.32)" stroke-width="1"/>
  <text x="70" y="356" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#f97316" text-anchor="middle">Workflows</text>
  <rect x="120" y="338" width="84" height="28" rx="7" fill="rgba(249,115,22,0.1)" stroke="rgba(249,115,22,0.32)" stroke-width="1"/>
  <text x="162" y="356" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#f97316" text-anchor="middle">Runners</text>
  <rect x="212" y="338" width="84" height="28" rx="7" fill="rgba(249,115,22,0.1)" stroke="rgba(249,115,22,0.32)" stroke-width="1"/>
  <text x="254" y="356" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#f97316" text-anchor="middle">Secrets</text>
  <line x1="418" y1="10" x2="418" y2="385" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  <text x="430" y="70" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#f97316">WORKFLOW TOPICS</text>
  <rect x="430" y="78" width="154" height="28" rx="7" fill="rgba(249,115,22,0.1)" stroke="rgba(249,115,22,0.28)" stroke-width="1"/>
  <text x="507" y="96" font-family="Arial,sans-serif" font-size="10" fill="#94a3b8" text-anchor="middle">Push / PR Triggers</text>
  <rect x="430" y="112" width="154" height="28" rx="7" fill="rgba(249,115,22,0.1)" stroke="rgba(249,115,22,0.28)" stroke-width="1"/>
  <text x="507" y="130" font-family="Arial,sans-serif" font-size="10" fill="#94a3b8" text-anchor="middle">Build &#38; Test</text>
  <rect x="430" y="146" width="154" height="28" rx="7" fill="rgba(249,115,22,0.1)" stroke="rgba(249,115,22,0.28)" stroke-width="1"/>
  <text x="507" y="164" font-family="Arial,sans-serif" font-size="10" fill="#94a3b8" text-anchor="middle">Docker Publish</text>
  <rect x="430" y="180" width="154" height="28" rx="7" fill="rgba(249,115,22,0.1)" stroke="rgba(249,115,22,0.28)" stroke-width="1"/>
  <text x="507" y="198" font-family="Arial,sans-serif" font-size="10" fill="#94a3b8" text-anchor="middle">Deploy to K8s</text>
  <rect x="430" y="214" width="154" height="28" rx="7" fill="rgba(249,115,22,0.1)" stroke="rgba(249,115,22,0.28)" stroke-width="1"/>
  <text x="507" y="232" font-family="Arial,sans-serif" font-size="10" fill="#94a3b8" text-anchor="middle">Matrix Builds</text>
  <rect x="430" y="248" width="154" height="28" rx="7" fill="rgba(249,115,22,0.1)" stroke="rgba(249,115,22,0.28)" stroke-width="1"/>
  <text x="507" y="266" font-family="Arial,sans-serif" font-size="10" fill="#94a3b8" text-anchor="middle">Environments</text>
  <rect x="430" y="282" width="154" height="28" rx="7" fill="rgba(249,115,22,0.1)" stroke="rgba(249,115,22,0.28)" stroke-width="1"/>
  <text x="507" y="300" font-family="Arial,sans-serif" font-size="10" fill="#94a3b8" text-anchor="middle">Custom Actions</text>
  <rect x="430" y="316" width="154" height="36" rx="10" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.32)" stroke-width="1"/>
  <text x="507" y="334" font-family="Arial Black,sans-serif" font-size="11" font-weight="900" fill="#9dcf40" text-anchor="middle">SIMPLIFIED</text>
  <text x="507" y="348" font-family="Arial,sans-serif" font-size="9" fill="#64748b" text-anchor="middle">Telugu Medium</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-gitlab-cicd.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#080606"/><stop offset="100%" stop-color="#0a0403"/></linearGradient>
    <linearGradient id="gl2" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#FC6D26"/><stop offset="100%" stop-color="#E24329"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="50%" cy="45%" r="65%"><stop offset="0%" stop-color="rgba(252,109,38,0.24)"/><stop offset="100%" stop-color="rgba(252,109,38,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#gl2)"/>
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="360" y="10" width="224" height="22" rx="11" fill="rgba(252,109,38,0.1)" stroke="rgba(252,109,38,0.4)" stroke-width="1"/>
  <text x="472" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#FC6D26" text-anchor="middle">FIRST EVER IN TELUGU</text>
  <text x="300" y="90" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#FC6D26" letter-spacing="6" text-anchor="middle">KING OF DEVOPS TOOLS</text>
  <text x="300" y="176" font-family="Arial Black,sans-serif" font-size="88" font-weight="900" fill="#ffffff" letter-spacing="-2" text-anchor="middle">GitLab</text>
  <text x="300" y="246" font-family="Arial Black,sans-serif" font-size="60" font-weight="900" fill="url(#gl2)" letter-spacing="5" text-anchor="middle">CI/CD</text>
  <text x="300" y="296" font-family="Arial Black,sans-serif" font-size="42" font-weight="900" fill="#334155" letter-spacing="3" text-anchor="middle">MASTERY</text>
  <rect x="40" y="318" width="120" height="48" rx="10" fill="rgba(252,109,38,0.12)" stroke="rgba(252,109,38,0.4)" stroke-width="1"/>
  <text x="100" y="338" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#FC6D26" text-anchor="middle">SOURCE</text>
  <text x="100" y="355" font-family="Arial,sans-serif" font-size="9" fill="#64748b" text-anchor="middle">GitLab Repo</text>
  <text x="165" y="347" font-family="Arial,sans-serif" font-size="18" fill="#FC6D26" text-anchor="middle">&#8594;</text>
  <rect x="174" y="318" width="120" height="48" rx="10" fill="rgba(252,109,38,0.12)" stroke="rgba(252,109,38,0.4)" stroke-width="1"/>
  <text x="234" y="338" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#FC6D26" text-anchor="middle">BUILD</text>
  <text x="234" y="355" font-family="Arial,sans-serif" font-size="9" fill="#64748b" text-anchor="middle">GitLab Runner</text>
  <text x="299" y="347" font-family="Arial,sans-serif" font-size="18" fill="#FC6D26" text-anchor="middle">&#8594;</text>
  <rect x="308" y="318" width="120" height="48" rx="10" fill="rgba(252,109,38,0.12)" stroke="rgba(252,109,38,0.4)" stroke-width="1"/>
  <text x="368" y="338" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#FC6D26" text-anchor="middle">TEST</text>
  <text x="368" y="355" font-family="Arial,sans-serif" font-size="9" fill="#64748b" text-anchor="middle">Auto DevOps</text>
  <text x="433" y="347" font-family="Arial,sans-serif" font-size="18" fill="#9dcf40" text-anchor="middle">&#8594;</text>
  <rect x="442" y="318" width="120" height="48" rx="10" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.4)" stroke-width="1"/>
  <text x="502" y="338" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#9dcf40" text-anchor="middle">DEPLOY</text>
  <text x="502" y="355" font-family="Arial,sans-serif" font-size="9" fill="#64748b" text-anchor="middle">Kubernetes</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-agile-scrum.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#060616"/><stop offset="100%" stop-color="#080820"/></linearGradient>
    <linearGradient id="pu" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#7c3aed"/><stop offset="100%" stop-color="#8b5cf6"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="30%" cy="48%" r="60%"><stop offset="0%" stop-color="rgba(124,58,237,0.22)"/><stop offset="100%" stop-color="rgba(124,58,237,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#pu)"/>
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="356" y="10" width="228" height="22" rx="11" fill="rgba(124,58,237,0.12)" stroke="rgba(124,58,237,0.4)" stroke-width="1"/>
  <text x="470" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#8b5cf6" text-anchor="middle">DEVOPS PREREQUISITE</text>
  <!-- Sprint cycle circles right -->
  <circle cx="492" cy="196" r="145" fill="none" stroke="rgba(124,58,237,0.08)" stroke-width="1.5"/>
  <circle cx="492" cy="196" r="105" fill="none" stroke="rgba(124,58,237,0.12)" stroke-width="1.5"/>
  <circle cx="492" cy="196" r="65" fill="none" stroke="rgba(124,58,237,0.18)" stroke-width="1.5"/>
  <circle cx="492" cy="196" r="28" fill="rgba(124,58,237,0.2)" stroke="rgba(124,58,237,0.55)" stroke-width="2"/>
  <text x="492" y="204" font-family="Arial Black,sans-serif" font-size="14" fill="#8b5cf6" text-anchor="middle">SPRINT</text>
  <!-- Scrum arrows on circle -->
  <path d="M492 51 A 145 145 0 0 1 637 196" fill="none" stroke="rgba(124,58,237,0.3)" stroke-width="2" marker-end="url(#arr)"/>
  <path d="M492 341 A 145 145 0 0 1 347 196" fill="none" stroke="rgba(124,58,237,0.2)" stroke-width="2"/>
  <!-- Labels on cycle -->
  <text x="574" y="126" font-family="Arial,sans-serif" font-size="9" fill="#7c3aed" text-anchor="middle">Plan</text>
  <text x="608" y="204" font-family="Arial,sans-serif" font-size="9" fill="#7c3aed" text-anchor="middle">Build</text>
  <text x="574" y="280" font-family="Arial,sans-serif" font-size="9" fill="#7c3aed" text-anchor="middle">Review</text>
  <text x="492" y="356" font-family="Arial,sans-serif" font-size="9" fill="#7c3aed" text-anchor="middle">Retrospect</text>
  <text x="28" y="94" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#7c3aed" letter-spacing="5">MASTER</text>
  <text x="28" y="180" font-family="Arial Black,sans-serif" font-size="100" font-weight="900" fill="#ffffff" letter-spacing="-3">Agile</text>
  <text x="28" y="252" font-family="Arial Black,sans-serif" font-size="72" font-weight="900" fill="url(#pu)" letter-spacing="-1">SCRUM</text>
  <text x="28" y="300" font-family="Arial Black,sans-serif" font-size="38" font-weight="900" fill="#334155" letter-spacing="3">OFFLINE</text>
  <rect x="28" y="322" width="84" height="28" rx="7" fill="rgba(124,58,237,0.1)" stroke="rgba(124,58,237,0.32)" stroke-width="1"/>
  <text x="70" y="340" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#8b5cf6" text-anchor="middle">Sprints</text>
  <rect x="120" y="322" width="84" height="28" rx="7" fill="rgba(124,58,237,0.1)" stroke="rgba(124,58,237,0.32)" stroke-width="1"/>
  <text x="162" y="340" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#8b5cf6" text-anchor="middle">Backlog</text>
  <rect x="212" y="322" width="84" height="28" rx="7" fill="rgba(124,58,237,0.1)" stroke="rgba(124,58,237,0.32)" stroke-width="1"/>
  <text x="254" y="340" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#8b5cf6" text-anchor="middle">Kanban</text>
  <rect x="28" y="358" width="100" height="22" rx="11" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.38)" stroke-width="1"/>
  <text x="78" y="373" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#9dcf40" text-anchor="middle">IN TELUGU</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-bash-scripting.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#030608"/><stop offset="100%" stop-color="#040809"/></linearGradient>
    <linearGradient id="yg" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#84cc16"/><stop offset="100%" stop-color="#a3e635"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="25%" cy="55%" r="60%"><stop offset="0%" stop-color="rgba(132,204,22,0.18)"/><stop offset="100%" stop-color="rgba(132,204,22,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <text x="-40" y="360" font-family="Arial Black,sans-serif" font-size="320" font-weight="900" fill="rgba(132,204,22,0.04)">$_</text>
  <rect x="0" y="0" width="600" height="4" fill="url(#yg)"/>
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="362" y="10" width="222" height="22" rx="11" fill="rgba(132,204,22,0.1)" stroke="rgba(132,204,22,0.4)" stroke-width="1"/>
  <text x="473" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#84cc16" text-anchor="middle">END-TO-END GUIDE</text>
  <text x="28" y="94" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#84cc16" letter-spacing="5">LINUX SHELL</text>
  <text x="28" y="188" font-family="Arial Black,sans-serif" font-size="130" font-weight="900" fill="#ffffff" letter-spacing="-5">BASH</text>
  <text x="28" y="258" font-family="Arial Black,sans-serif" font-size="54" font-weight="900" fill="url(#yg)" letter-spacing="2">SCRIPTING</text>
  <text x="28" y="302" font-family="Arial Black,sans-serif" font-size="40" font-weight="900" fill="#84cc16" letter-spacing="2">FOR DEVOPS</text>
  <rect x="28" y="324" width="82" height="28" rx="7" fill="rgba(132,204,22,0.1)" stroke="rgba(132,204,22,0.32)" stroke-width="1"/>
  <text x="69" y="342" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#84cc16" text-anchor="middle">Variables</text>
  <rect x="118" y="324" width="82" height="28" rx="7" fill="rgba(132,204,22,0.1)" stroke="rgba(132,204,22,0.32)" stroke-width="1"/>
  <text x="159" y="342" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#84cc16" text-anchor="middle">Loops</text>
  <rect x="208" y="324" width="82" height="28" rx="7" fill="rgba(132,204,22,0.1)" stroke="rgba(132,204,22,0.32)" stroke-width="1"/>
  <text x="249" y="342" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#84cc16" text-anchor="middle">Functions</text>
  <rect x="28" y="360" width="82" height="22" rx="6" fill="rgba(132,204,22,0.1)" stroke="rgba(132,204,22,0.32)" stroke-width="1"/>
  <text x="69" y="375" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#84cc16" text-anchor="middle">Cron Jobs</text>
  <rect x="118" y="360" width="82" height="22" rx="6" fill="rgba(132,204,22,0.1)" stroke="rgba(132,204,22,0.32)" stroke-width="1"/>
  <text x="159" y="375" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#84cc16" text-anchor="middle">Regex</text>
  <!-- Right: terminal mockup fills right half -->
  <line x1="322" y1="10" x2="322" y2="385" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  <rect x="332" y="46" width="252" height="306" rx="10" fill="rgba(0,0,0,0.55)" stroke="rgba(132,204,22,0.2)" stroke-width="1"/>
  <rect x="332" y="46" width="252" height="24" rx="8" fill="rgba(132,204,22,0.08)"/>
  <circle cx="350" cy="58" r="4" fill="rgba(232,65,24,0.6)"/>
  <circle cx="365" cy="58" r="4" fill="rgba(234,179,8,0.6)"/>
  <circle cx="380" cy="58" r="4" fill="rgba(132,204,22,0.6)"/>
  <text x="458" y="62" font-family="Courier New,monospace" font-size="8" fill="#475569" text-anchor="middle">script.sh</text>
  <text x="342" y="90" font-family="Courier New,monospace" font-size="10" fill="#84cc16">#!/bin/bash</text>
  <text x="342" y="108" font-family="Courier New,monospace" font-size="9" fill="#94a3b8">NAME="DevOps"</text>
  <text x="342" y="126" font-family="Courier New,monospace" font-size="9" fill="#64748b">echo "Hello $NAME"</text>
  <text x="342" y="148" font-family="Courier New,monospace" font-size="10" fill="#84cc16">for i in {1..10}; do</text>
  <text x="342" y="166" font-family="Courier New,monospace" font-size="9" fill="#64748b">  echo "Loop $i"</text>
  <text x="342" y="184" font-family="Courier New,monospace" font-size="9" fill="#64748b">done</text>
  <text x="342" y="206" font-family="Courier New,monospace" font-size="10" fill="#84cc16">function backup() {</text>
  <text x="342" y="224" font-family="Courier New,monospace" font-size="9" fill="#64748b">  tar -czf bk.tar.gz /opt</text>
  <text x="342" y="242" font-family="Courier New,monospace" font-size="9" fill="#64748b">  echo "Backup done"</text>
  <text x="342" y="260" font-family="Courier New,monospace" font-size="9" fill="#84cc16">}</text>
  <text x="342" y="282" font-family="Courier New,monospace" font-size="10" fill="#84cc16">if [ $? -eq 0 ]; then</text>
  <text x="342" y="300" font-family="Courier New,monospace" font-size="9" fill="#64748b">  echo "Success"</text>
  <text x="342" y="318" font-family="Courier New,monospace" font-size="9" fill="#84cc16">fi</text>
  <text x="342" y="338" font-family="Courier New,monospace" font-size="9" fill="#94a3b8">&#35; Real Project Scripts</text>
  <text x="342" y="346" font-family="Courier New,monospace" font-size="10" fill="#84cc16">$ _</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-kubernetes-advanced.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#020a1c"/><stop offset="100%" stop-color="#030c1e"/></linearGradient>
    <linearGradient id="kb" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#326CE5"/><stop offset="100%" stop-color="#4d87f5"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="72%" cy="46%" r="55%"><stop offset="0%" stop-color="rgba(50,108,229,0.22)"/><stop offset="100%" stop-color="rgba(50,108,229,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#kb)"/>
  <!-- Large K8s wheel right -->
  <circle cx="475" cy="196" r="152" fill="none" stroke="rgba(50,108,229,0.08)" stroke-width="1.5"/>
  <circle cx="475" cy="196" r="112" fill="none" stroke="rgba(50,108,229,0.12)" stroke-width="1.5"/>
  <circle cx="475" cy="196" r="72" fill="none" stroke="rgba(50,108,229,0.18)" stroke-width="1.5"/>
  <circle cx="475" cy="196" r="30" fill="rgba(50,108,229,0.22)" stroke="rgba(50,108,229,0.58)" stroke-width="2"/>
  <text x="475" y="204" font-family="Arial Black,sans-serif" font-size="14" fill="#4d87f5" text-anchor="middle">K8s</text>
  <line x1="475" y1="44" x2="475" y2="166" stroke="rgba(50,108,229,0.28)" stroke-width="2"/>
  <line x1="475" y1="226" x2="475" y2="348" stroke="rgba(50,108,229,0.28)" stroke-width="2"/>
  <line x1="323" y1="196" x2="445" y2="196" stroke="rgba(50,108,229,0.28)" stroke-width="2"/>
  <line x1="505" y1="196" x2="627" y2="196" stroke="rgba(50,108,229,0.28)" stroke-width="2"/>
  <line x1="344" y1="65" x2="407" y2="152" stroke="rgba(50,108,229,0.2)" stroke-width="2"/>
  <line x1="606" y1="65" x2="543" y2="152" stroke="rgba(50,108,229,0.2)" stroke-width="2"/>
  <line x1="344" y1="327" x2="407" y2="240" stroke="rgba(50,108,229,0.2)" stroke-width="2"/>
  <line x1="606" y1="327" x2="543" y2="240" stroke="rgba(50,108,229,0.2)" stroke-width="2"/>
  <!-- TIF brand -->
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="330" y="10" width="254" height="22" rx="11" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.38)" stroke-width="1"/>
  <text x="457" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#9dcf40" text-anchor="middle">&#x2713; JOB READY</text>
  <!-- Main left title -->
  <text x="28" y="94" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#326CE5" letter-spacing="4">KUBERNETES</text>
  <text x="28" y="196" font-family="Arial Black,sans-serif" font-size="108" font-weight="900" fill="#ffffff" letter-spacing="-3">K8s</text>
  <text x="28" y="250" font-family="Arial Black,sans-serif" font-size="36" font-weight="900" fill="url(#kb)" letter-spacing="1">BASICS TO ADVANCED</text>
  <text x="28" y="292" font-family="Arial Black,sans-serif" font-size="40" font-weight="900" fill="#9dcf40" letter-spacing="3">JOB READY</text>
  <!-- Learning path chips -->
  <rect x="28" y="314" width="72" height="28" rx="7" fill="rgba(50,108,229,0.12)" stroke="rgba(50,108,229,0.35)" stroke-width="1"/>
  <text x="64" y="332" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#4d87f5" text-anchor="middle">Pods</text>
  <rect x="108" y="314" width="72" height="28" rx="7" fill="rgba(50,108,229,0.12)" stroke="rgba(50,108,229,0.35)" stroke-width="1"/>
  <text x="144" y="332" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#4d87f5" text-anchor="middle">Services</text>
  <rect x="188" y="314" width="72" height="28" rx="7" fill="rgba(50,108,229,0.12)" stroke="rgba(50,108,229,0.35)" stroke-width="1"/>
  <text x="224" y="332" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#4d87f5" text-anchor="middle">Helm</text>
  <rect x="28" y="350" width="72" height="22" rx="6" fill="rgba(50,108,229,0.12)" stroke="rgba(50,108,229,0.35)" stroke-width="1"/>
  <text x="64" y="365" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#4d87f5" text-anchor="middle">RBAC</text>
  <rect x="108" y="350" width="72" height="22" rx="6" fill="rgba(50,108,229,0.12)" stroke="rgba(50,108,229,0.35)" stroke-width="1"/>
  <text x="144" y="365" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#4d87f5" text-anchor="middle">Storage</text>
  <rect x="188" y="350" width="72" height="22" rx="6" fill="rgba(50,108,229,0.12)" stroke="rgba(50,108,229,0.35)" stroke-width="1"/>
  <text x="224" y="365" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#4d87f5" text-anchor="middle">Network</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-azure-cloud.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#020a18"/><stop offset="100%" stop-color="#030c1c"/></linearGradient>
    <linearGradient id="az" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#0078D4"/><stop offset="100%" stop-color="#2196f3"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <radialGradient id="gl" cx="28%" cy="50%" r="60%"><stop offset="0%" stop-color="rgba(0,120,212,0.24)"/><stop offset="100%" stop-color="rgba(0,120,212,0)"/></radialGradient>
    <radialGradient id="gr" cx="78%" cy="35%" r="50%"><stop offset="0%" stop-color="rgba(0,120,212,0.14)"/><stop offset="100%" stop-color="rgba(0,120,212,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <rect width="600" height="400" fill="url(#gr)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#az)"/>
  <!-- Azure logo inspired triangle -->
  <polygon points="480,40 580,220 380,220" fill="rgba(0,120,212,0.06)" stroke="rgba(0,120,212,0.18)" stroke-width="1.5"/>
  <polygon points="460,80 540,200 400,200" fill="rgba(0,120,212,0.08)" stroke="rgba(0,120,212,0.12)" stroke-width="1"/>
  <polygon points="480,110 530,190 440,190" fill="rgba(0,120,212,0.12)" stroke="rgba(0,120,212,0.2)" stroke-width="1"/>
  <!-- TIF brand -->
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="360" y="10" width="224" height="22" rx="11" fill="rgba(0,120,212,0.12)" stroke="rgba(0,120,212,0.4)" stroke-width="1"/>
  <text x="472" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#0078D4" text-anchor="middle">IN TELUGU</text>
  <!-- Main title left -->
  <text x="28" y="94" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#0078D4" letter-spacing="4">MICROSOFT</text>
  <text x="28" y="192" font-family="Arial Black,sans-serif" font-size="98" font-weight="900" fill="#ffffff" letter-spacing="-2">Azure</text>
  <text x="28" y="258" font-family="Arial Black,sans-serif" font-size="52" font-weight="900" fill="url(#az)" letter-spacing="1">CLOUD ADMIN</text>
  <text x="28" y="300" font-family="Arial Black,sans-serif" font-size="32" font-weight="900" fill="#334155" letter-spacing="4">MASTER</text>
  <!-- Right service chips -->
  <line x1="316" y1="10" x2="316" y2="385" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  <rect x="326" y="48" width="258" height="34" rx="8" fill="rgba(0,120,212,0.12)" stroke="rgba(0,120,212,0.32)" stroke-width="1"/>
  <text x="366" y="70" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#2196f3">Azure VM &#38; VNet</text>
  <rect x="326" y="88" width="258" height="34" rx="8" fill="rgba(0,120,212,0.12)" stroke="rgba(0,120,212,0.32)" stroke-width="1"/>
  <text x="366" y="110" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#2196f3">Azure AKS</text>
  <rect x="326" y="128" width="258" height="34" rx="8" fill="rgba(0,120,212,0.12)" stroke="rgba(0,120,212,0.32)" stroke-width="1"/>
  <text x="366" y="150" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#2196f3">Azure DevOps Pipelines</text>
  <rect x="326" y="168" width="258" height="34" rx="8" fill="rgba(0,120,212,0.12)" stroke="rgba(0,120,212,0.32)" stroke-width="1"/>
  <text x="366" y="190" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#2196f3">Azure Storage</text>
  <rect x="326" y="208" width="258" height="34" rx="8" fill="rgba(0,120,212,0.12)" stroke="rgba(0,120,212,0.32)" stroke-width="1"/>
  <text x="366" y="230" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#2196f3">Azure Active Directory</text>
  <rect x="326" y="248" width="258" height="34" rx="8" fill="rgba(0,120,212,0.12)" stroke="rgba(0,120,212,0.32)" stroke-width="1"/>
  <text x="366" y="270" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#2196f3">Azure Functions</text>
  <rect x="326" y="288" width="258" height="34" rx="8" fill="rgba(0,120,212,0.12)" stroke="rgba(0,120,212,0.32)" stroke-width="1"/>
  <text x="366" y="310" font-family="Arial,sans-serif" font-size="12" font-weight="700" fill="#2196f3">Monitor &#38; Log Analytics</text>
  <rect x="326" y="328" width="258" height="34" rx="8" fill="rgba(157,207,64,0.1)" stroke="rgba(157,207,64,0.32)" stroke-width="1"/>
  <text x="455" y="350" font-family="Arial Black,sans-serif" font-size="12" font-weight="900" fill="#9dcf40" text-anchor="middle">JOB READY</text>
  <rect x="28" y="322" width="82" height="22" rx="6" fill="rgba(0,120,212,0.1)" stroke="rgba(0,120,212,0.32)" stroke-width="1"/>
  <text x="69" y="337" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#2196f3" text-anchor="middle">Az-104</text>
  <rect x="118" y="322" width="82" height="22" rx="6" fill="rgba(0,120,212,0.1)" stroke="rgba(0,120,212,0.32)" stroke-width="1"/>
  <text x="159" y="337" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#2196f3" text-anchor="middle">Az-900</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

covers["course-devops-project-jobready.svg"] = '''<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#050a10"/><stop offset="100%" stop-color="#070c12"/></linearGradient>
    <linearGradient id="tl" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#06b6d4"/><stop offset="100%" stop-color="#22d3ee"/></linearGradient>
    <linearGradient id="og" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#e84118"/><stop offset="100%" stop-color="#ff6b35"/></linearGradient>
    <linearGradient id="gd" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#9dcf40"/><stop offset="100%" stop-color="#b8e05a"/></linearGradient>
    <radialGradient id="gl" cx="30%" cy="50%" r="60%"><stop offset="0%" stop-color="rgba(6,182,212,0.2)"/><stop offset="100%" stop-color="rgba(6,182,212,0)"/></radialGradient>
  </defs>
  <rect width="600" height="400" fill="url(#bg)"/>
  <rect width="600" height="400" fill="url(#gl)"/>
  <pattern id="dt" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="0.7" fill="rgba(255,255,255,0.04)"/></pattern>
  <rect width="600" height="400" fill="url(#dt)"/>
  <rect x="0" y="0" width="600" height="4" fill="url(#tl)"/>
  <!-- TIF brand -->
  <rect x="16" y="12" width="40" height="18" rx="4" fill="rgba(232,65,24,0.18)" stroke="rgba(232,65,24,0.45)" stroke-width="0.8"/>
  <text x="36" y="25" font-family="Arial Black,sans-serif" font-size="9" font-weight="900" fill="#e84118" text-anchor="middle">TIF</text>
  <rect x="362" y="10" width="222" height="22" rx="11" fill="rgba(6,182,212,0.1)" stroke="rgba(6,182,212,0.4)" stroke-width="1"/>
  <text x="473" y="25" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#06b6d4" text-anchor="middle">IN ENGLISH</text>
  <!-- Main title -->
  <text x="28" y="88" font-family="Arial,sans-serif" font-size="13" font-weight="700" fill="#06b6d4" letter-spacing="5">REAL WORLD</text>
  <text x="28" y="172" font-family="Arial Black,sans-serif" font-size="88" font-weight="900" fill="#ffffff" letter-spacing="-2">DevOps</text>
  <text x="28" y="234" font-family="Arial Black,sans-serif" font-size="56" font-weight="900" fill="url(#tl)" letter-spacing="-1">PROJECT</text>
  <text x="28" y="284" font-family="Arial Black,sans-serif" font-size="54" font-weight="900" fill="url(#gd)" letter-spacing="2">JOB READY</text>
  <!-- Tool strip -->
  <rect x="28" y="304" width="68" height="26" rx="7" fill="rgba(6,182,212,0.1)" stroke="rgba(6,182,212,0.3)" stroke-width="1"/>
  <text x="62" y="321" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#22d3ee" text-anchor="middle">Docker</text>
  <rect x="104" y="304" width="68" height="26" rx="7" fill="rgba(6,182,212,0.1)" stroke="rgba(6,182,212,0.3)" stroke-width="1"/>
  <text x="138" y="321" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#22d3ee" text-anchor="middle">K8s</text>
  <rect x="180" y="304" width="68" height="26" rx="7" fill="rgba(6,182,212,0.1)" stroke="rgba(6,182,212,0.3)" stroke-width="1"/>
  <text x="214" y="321" font-family="Arial,sans-serif" font-size="9" font-weight="700" fill="#22d3ee" text-anchor="middle">Monitoring</text>
  <!-- Right: company logos panel -->
  <line x1="318" y1="10" x2="318" y2="385" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  <text x="466" y="72" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#06b6d4" text-anchor="middle">PROJECT USED IN</text>
  <line x1="330" y1="80" x2="584" y2="80" stroke="rgba(6,182,212,0.15)" stroke-width="1"/>
  <rect x="330" y="90" width="118" height="42" rx="8" fill="rgba(0,0,0,0.4)" stroke="rgba(6,182,212,0.2)" stroke-width="1"/>
  <text x="389" y="116" font-family="Arial Black,sans-serif" font-size="14" fill="#22d3ee" text-anchor="middle">IBM</text>
  <rect x="460" y="90" width="118" height="42" rx="8" fill="rgba(0,0,0,0.4)" stroke="rgba(6,182,212,0.2)" stroke-width="1"/>
  <text x="519" y="116" font-family="Arial,sans-serif" font-size="11" font-weight="700" fill="#22d3ee" text-anchor="middle">Kyndryl</text>
  <rect x="330" y="140" width="118" height="42" rx="8" fill="rgba(0,0,0,0.4)" stroke="rgba(6,182,212,0.2)" stroke-width="1"/>
  <text x="389" y="166" font-family="Arial,sans-serif" font-size="11" font-weight="700" fill="#22d3ee" text-anchor="middle">Capgemini</text>
  <rect x="460" y="140" width="118" height="42" rx="8" fill="rgba(0,0,0,0.4)" stroke="rgba(6,182,212,0.2)" stroke-width="1"/>
  <text x="519" y="166" font-family="Arial,sans-serif" font-size="11" font-weight="700" fill="#22d3ee" text-anchor="middle">Cognizant</text>
  <rect x="330" y="190" width="118" height="42" rx="8" fill="rgba(0,0,0,0.4)" stroke="rgba(6,182,212,0.2)" stroke-width="1"/>
  <text x="389" y="216" font-family="Arial,sans-serif" font-size="11" font-weight="700" fill="#22d3ee" text-anchor="middle">Dell</text>
  <rect x="460" y="190" width="118" height="42" rx="8" fill="rgba(0,0,0,0.4)" stroke="rgba(6,182,212,0.2)" stroke-width="1"/>
  <text x="519" y="216" font-family="Arial,sans-serif" font-size="11" font-weight="700" fill="#22d3ee" text-anchor="middle">Infosys</text>
  <!-- Monitoring/Observability section -->
  <rect x="330" y="244" width="248" height="44" rx="10" fill="rgba(6,182,212,0.08)" stroke="rgba(6,182,212,0.22)" stroke-width="1"/>
  <text x="454" y="262" font-family="Arial,sans-serif" font-size="10" font-weight="700" fill="#06b6d4" text-anchor="middle">MONITORING &#38; OBSERVABILITY</text>
  <text x="454" y="279" font-family="Arial,sans-serif" font-size="9" fill="#475569" text-anchor="middle">Prometheus &#183; Grafana &#183; ELK Stack</text>
  <!-- Pre-req and applies-to badges -->
  <rect x="330" y="300" width="248" height="24" rx="7" fill="rgba(232,65,24,0.08)" stroke="rgba(232,65,24,0.25)" stroke-width="1"/>
  <text x="454" y="316" font-family="Arial,sans-serif" font-size="9" fill="#e84118" text-anchor="middle">Pre-Req: DevOps Basics</text>
  <rect x="330" y="330" width="248" height="24" rx="7" fill="rgba(157,207,64,0.08)" stroke="rgba(157,207,64,0.28)" stroke-width="1"/>
  <text x="454" y="346" font-family="Arial,sans-serif" font-size="9" fill="#9dcf40" text-anchor="middle">0 to 15 yrs Experience Candidates</text>
  <text x="300" y="392" font-family="Arial,sans-serif" font-size="9" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com &#183; Tech IT Factory</text>
</svg>'''

for fname, svg in covers.items():
    path = os.path.join(out, fname)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Written: {fname}")

print("Done.")
