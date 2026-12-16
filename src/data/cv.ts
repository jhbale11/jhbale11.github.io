type Part = { text: string; href?: string };
type Education = { school: string; unit: string; unitUrl?: string; degree: Part[]; period: string; place: string; notes: string[] };

export const education: Education[] = [
  {
    school: 'Seoul National University',
    unit: 'Graduate School of Convergence Science & Technology',
    unitUrl: 'https://convergence.snu.ac.kr/',
    degree: [{ text: 'Ph.D. (Integrated M.S./Ph.D.), Department of Intelligence and Information' }],
    period: 'Aug 2022 – Feb 2027',
    place: 'Seoul, Korea',
    notes: [
      'Human-Centered Computing Lab · Advisor: Prof. Bongwon Suh · Degree conferral: Feb 2027',
      'Dissertation: LLM-Augmented Interface Design for Domain Experts (completed Dec 2026)',
    ],
  },
  {
    school: 'Seoul National University',
    unit: 'College of Liberal Studies',
    unitUrl: 'https://cls.snu.ac.kr/',
    degree: [
      { text: 'B.S. in ' },
      { text: 'Electrical & Computer Engineering', href: 'https://ece.snu.ac.kr/' },
      { text: '; B.S. in ' },
      { text: 'Information Science & Culture', href: 'https://isc.snu.ac.kr/' },
    ],
    period: 'Mar 2015 – Aug 2022',
    place: 'Seoul, Korea',
    notes: ['GPA 3.96 / 4.3'],
  },
];

export const honors = [
  { title: 'Yulchon AI Young Researcher Scholarship (AI+X)', org: 'Nongshim Yulchon Foundation & SNU AI Institute', when: 'Sep 2026' },
  { title: 'Best Full Paper Award', org: 'International Conference on Intelligent Tutoring Systems (ITS 2026) — DEBSIM', when: 'Jun 2026', href: '/publications/debsim' },
  { title: 'Student Travel Award', org: 'Cognitive Science Society (CogSci 2026) — Co-Overcooked', when: 'Jul 2026', href: '/publications/co-overcooked' },
  { title: '3rd Place, Big-Data Financial Investment Model (FIM) Showcase', org: 'SNU College of Engineering & QUANTIT', when: 'Aug 2023' },
  { title: 'Excellence Award, SME Closure Prediction Challenge', org: 'NICE D&B', when: 'Dec 2022' },
];

export const experience = [
  {
    role: 'XAI Researcher (Contract)',
    org: 'Qraft Technologies',
    period: 'Dec 2021 – Jul 2022',
    body: 'Explainable AI for time-series forecasting (Temporal Fusion Transformer, IMV-LSTM, DARNN, DLinear); macro-data asset allocation; launched the Eugene OCIO Fund with XAI visualization (Tableau, Streamlit).',
  },
  {
    role: 'Lab Intern',
    org: 'Human-Centered Computing Lab, SNU',
    period: 'Jul 2021 – Dec 2021',
    body: 'Shopping-pattern analysis and next-purchase-date modeling with ML/DL.',
  },
  {
    role: 'Research Intern',
    org: 'System Semiconductor for AI (SSAI), SNU',
    period: 'Mar 2021 – Jun 2021',
    body: 'Remote proctoring for non-face-to-face testing; on-device object detection (YOLOv5, MobileNetV2).',
  },
];

export const teaching = [
  { role: 'Teaching Assistant', course: 'Samsung Electronics DS2 Program (Data Scientist Training)', period: '2022 – 2025' },
  { role: 'Teaching Assistant', course: 'Digital Forensics — Dept. of Mathematical & Information Sciences, SNU', period: '2024 – 2026' },
  { role: 'Mentor (2024) & Coordinator (2025)', course: 'LG AI Youth Camp', period: '2024 – 2025' },
  { role: 'Teaching Assistant', course: 'Social Computing, SNU', period: '2024 – 2026' },
];

export const skills = [
  { label: 'GenAI & LLMs', body: 'Architecting and deploying agentic, multi-agent LLM systems and RAG pipelines at scale; OpenAI, Anthropic and open-source models (Llama, Hugging Face); prompt engineering and systematic LLM evaluation.' },
  { label: 'Programming', body: 'Python (primary), TypeScript, JavaScript, SQL, R.' },
  { label: 'Full-Stack & Deployment', body: 'React, Node.js, REST APIs; Git-based development and CI/CD; Docker; production deployment on AWS / GCP.' },
  { label: 'Data', body: 'Relational (PostgreSQL), non-relational and vector (pgvector), and time-series / streaming data structures.' },
  { label: 'ML Frameworks & Tools', body: 'PyTorch, Hugging Face, Tableau, Streamlit.' },
  { label: 'Leadership & Communication', body: 'Led multi-author research projects from prototype to production; mentor and TA across Samsung DS2, LG AI Youth Camp and SNU courses; experienced guiding non-technical stakeholders in fast-paced settings.' },
];

export const certifications = [
  'SQL Developer (SQLD)',
  'Engineer Big Data Analysis (빅데이터분석기사)',
  'Big-Data Financial Investment Model Research (FIM), SNU & QUANTIT (2023)',
];
