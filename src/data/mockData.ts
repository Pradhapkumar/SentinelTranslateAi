// Mock data for the SentinelTranslate AI prototype

export const mockStats = {
  todayDocuments: 47,
  images: 23,
  pdfs: 15,
  translations: 9,
  ocrAccuracy: 96.8,
  translationAccuracy: 94.2,
  processingTime: 2.3,
  offlineStatus: true,
};

export const mockSystemHealth = {
  cpu: 34,
  ram: 61,
  storage: 42,
  gpu: 28,
  services: {
    fastapi: 'online',
    sqlite: 'online',
    ocr: 'online',
    translation: 'online',
    knowledgeBase: 'online',
  },
};

export const mockTranslationHistory = [
  {
    id: '1',
    timestamp: '2026-07-27T14:32:00Z',
    type: 'image',
    sourceLanguage: 'Hindi',
    targetLanguage: 'English',
    status: 'completed',
    ocrAccuracy: 98.2,
    translationQuality: 95.1,
    latency: 2100,
    user: 'AGENT-7',
    module: 'OCR+NMT',
    docClass: 'Government Notice',
  },
  {
    id: '2',
    timestamp: '2026-07-27T13:15:00Z',
    type: 'pdf',
    sourceLanguage: 'Bengali',
    targetLanguage: 'English',
    status: 'completed',
    ocrAccuracy: 94.7,
    translationQuality: 92.3,
    latency: 4200,
    user: 'AGENT-12',
    module: 'PDF+NMT',
    docClass: 'Legal',
  },
  {
    id: '3',
    timestamp: '2026-07-27T12:08:00Z',
    type: 'text',
    sourceLanguage: 'Tamil',
    targetLanguage: 'English',
    status: 'completed',
    ocrAccuracy: 100,
    translationQuality: 96.8,
    latency: 890,
    user: 'AGENT-3',
    module: 'NMT',
    docClass: 'Military',
  },
  {
    id: '4',
    timestamp: '2026-07-27T11:45:00Z',
    type: 'image',
    sourceLanguage: 'Urdu',
    targetLanguage: 'English',
    status: 'failed',
    ocrAccuracy: 72.1,
    translationQuality: 0,
    latency: 1500,
    user: 'AGENT-5',
    module: 'OCR',
    docClass: 'Immigration',
  },
  {
    id: '5',
    timestamp: '2026-07-27T10:22:00Z',
    type: 'pdf',
    sourceLanguage: 'Marathi',
    targetLanguage: 'English',
    status: 'completed',
    ocrAccuracy: 97.5,
    translationQuality: 93.6,
    latency: 3800,
    user: 'AGENT-8',
    module: 'PDF+NMT',
    docClass: 'Historical',
  },
];

export const mockNERResult = {
  entities: [
    { id: 1, text: 'Rajesh Kumar Singh', type: 'PERSON', start: 12, end: 30, confidence: 0.97 },
    { id: 2, text: 'New Delhi', type: 'LOCATION', start: 45, end: 54, confidence: 0.99 },
    { id: 3, text: 'Ministry of External Affairs', type: 'ORGANIZATION', start: 78, end: 106, confidence: 0.95 },
    { id: 4, text: '15 August 2026', type: 'DATE', start: 120, end: 134, confidence: 0.98 },
    { id: 5, text: '+91-9876543210', type: 'PHONE', start: 150, end: 164, confidence: 0.96 },
    { id: 6, text: 'K9827364A', type: 'PASSPORT', start: 180, end: 189, confidence: 0.94 },
    { id: 7, text: 'Mumbai Port Authority', type: 'ORGANIZATION', start: 210, end: 231, confidence: 0.91 },
    { id: 8, text: 'rajesh.k@gov.in', type: 'EMAIL', start: 245, end: 260, confidence: 0.99 },
  ],
};

export const mockOCRResult = {
  text: `सूचना पत्र
दिनांक: १५ जुलाई २०२६

प्रिय महोदय,

इस पत्र के माध्यम से आपको सूचित किया जाता है कि दिनांक
२५ जुलाई २०२६ को नई दिल्ली स्थित मुख्यालय में एक
महत्वपूर्ण बैठक आयोजित की जाएगी।

आपसे अनुरोध है कि उक्त बैठक में अपनी उपस्थिति सुनिश्चित करें।

भवदीय,
राजेश कुमार सिंह
संयुक्त सचिव`,
  confidence: 96.8,
  detectedLanguage: 'Hindi (Devanagari)',
  wordCount: 67,
  unicodeCount: 412,
  processingTime: 1847,
  boundingBoxes: [],
};

export const mockTranslationResult = {
  originalText: mockOCRResult.text,
  detectedLanguage: 'Hindi',
  translationMemoryHit: false,
  aiTranslation: `Notice Letter
Date: 15 July 2026

Dear Sir,

Through this letter, you are hereby informed that on
25 July 2026, an important meeting will be held at the
headquarters located in New Delhi.

You are requested to ensure your presence in the said meeting.

Yours sincerely,
Rajesh Kumar Singh
Joint Secretary`,
  contextEnhanced: true,
  translationModel: 'IndicTrans2',
  translationQuality: 94.2,
  processingTime: 923,
};

export const mockKnowledgeBase = [
  {
    id: 1,
    title: 'Government Circular Templates',
    category: 'Government',
    entries: 1247,
    lastUpdated: '2026-07-20',
    size: '234 MB',
  },
  {
    id: 2,
    title: 'Legal Terminology Database',
    category: 'Legal',
    entries: 8934,
    lastUpdated: '2026-07-15',
    size: '891 MB',
  },
  {
    id: 3,
    title: 'Military Glossary',
    category: 'Defense',
    entries: 3421,
    lastUpdated: '2026-07-22',
    size: '412 MB',
  },
  {
    id: 4,
    title: 'Immigration & Visa Phrases',
    category: 'Immigration',
    entries: 2187,
    lastUpdated: '2026-07-18',
    size: '178 MB',
  },
  {
    id: 5,
    title: 'Disaster Management Reports',
    category: 'Emergency',
    entries: 956,
    lastUpdated: '2026-07-25',
    size: '67 MB',
  },
];

export const mockAuditLog = [
  {
    id: 1,
    timestamp: '2026-07-27T14:32:18Z',
    status: 'success',
    latency: 2100,
    user: 'AGENT-7',
    module: 'OCR_ENGINE',
    action: 'DOCUMENT_PROCESSED',
    sessionId: 'SES-A7B2C',
  },
  {
    id: 2,
    timestamp: '2026-07-27T13:15:44Z',
    status: 'success',
    latency: 4200,
    user: 'AGENT-12',
    module: 'NMT_ENGINE',
    action: 'TRANSLATION_COMPLETE',
    sessionId: 'SES-B3D1E',
  },
  {
    id: 3,
    timestamp: '2026-07-27T12:08:02Z',
    status: 'success',
    latency: 890,
    user: 'AGENT-3',
    module: 'NER_ENGINE',
    action: 'ENTITY_EXTRACTION',
    sessionId: 'SES-C5F4A',
  },
  {
    id: 4,
    timestamp: '2026-07-27T11:45:30Z',
    status: 'error',
    latency: 1500,
    user: 'AGENT-5',
    module: 'OCR_ENGINE',
    action: 'LOW_CONFIDENCE_ABORT',
    sessionId: 'SES-D8G7B',
  },
  {
    id: 5,
    timestamp: '2026-07-27T10:22:15Z',
    status: 'success',
    latency: 3800,
    user: 'AGENT-8',
    module: 'PDF_PROCESSOR',
    action: 'PDF_EXTRACTION',
    sessionId: 'SES-E2H9C',
  },
  {
    id: 6,
    timestamp: '2026-07-27T09:55:00Z',
    status: 'warning',
    latency: 2900,
    user: 'AGENT-1',
    module: 'TRANSLATION_MEMORY',
    action: 'CACHE_MISS',
    sessionId: 'SES-F6I0D',
  },
];

export const mockAnalyticsData = {
  daily: [
    { date: '07/21', documents: 34, accuracy: 94.2, time: 2.8 },
    { date: '07/22', documents: 42, accuracy: 95.1, time: 2.5 },
    { date: '07/23', documents: 28, accuracy: 93.8, time: 3.1 },
    { date: '07/24', documents: 51, accuracy: 96.0, time: 2.2 },
    { date: '07/25', documents: 39, accuracy: 95.5, time: 2.4 },
    { date: '07/26', documents: 63, accuracy: 97.2, time: 1.9 },
    { date: '07/27', documents: 47, accuracy: 96.8, time: 2.3 },
  ],
  languages: [
    { name: 'Hindi', value: 38 },
    { name: 'Bengali', value: 22 },
    { name: 'Tamil', value: 15 },
    { name: 'Telugu', value: 12 },
    { name: 'Urdu', value: 8 },
    { name: 'Others', value: 5 },
  ],
  docTypes: [
    { name: 'Govt Notice', value: 32 },
    { name: 'Legal', value: 24 },
    { name: 'Military', value: 18 },
    { name: 'Immigration', value: 14 },
    { name: 'Historical', value: 12 },
  ],
};

export const LANGUAGES = [
  'Hindi', 'Bengali', 'Tamil', 'Telugu', 'Kannada', 
  'Malayalam', 'Marathi', 'Gujarati', 'Punjabi', 'Odia',
  'Urdu', 'Sanskrit', 'Assamese', 'Maithili', 'Nepali',
  'Arabic', 'Persian', 'Chinese', 'Russian', 'French',
];

export const SUPPORTED_MODELS = [
  { id: 'indicTrans2', name: 'IndicTrans2', type: 'Primary', status: 'online' },
  { id: 'nllb', name: 'NLLB-200', type: 'Secondary', status: 'online' },
  { id: 'gemma', name: 'Gemma 2B', type: 'Context', status: 'online' },
  { id: 'paddleocr', name: 'PaddleOCR', type: 'OCR', status: 'online' },
  { id: 'fasttext', name: 'FastText LID', type: 'Lang Detection', status: 'online' },
];
