import { useState } from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { AnimatePresence } from 'framer-motion';

import LoadingScreen from './pages/Loading/LoadingScreen';
import LandingPage from './pages/Landing/LandingPage';
import AppLayout from './components/layout/AppLayout';
import Dashboard from './pages/Dashboard/Dashboard';
import UploadCenter from './pages/TranslateImage/UploadCenter';
import TranslatePDF from './pages/TranslatePDF/TranslatePDF';
import TranslateText from './pages/TranslateText/TranslateText';
import OCRSandbox from './pages/OCRSandbox/OCRSandbox';
import TranslationResult from './pages/Translation/TranslationResult';
import HistoryPage from './pages/History/HistoryPage';
import Analytics from './pages/Analytics/Analytics';
import KnowledgeBase from './pages/KnowledgeBase/KnowledgeBase';
import NERPage from './pages/NER/NERPage';
import SystemHealth from './pages/Health/SystemHealth';
import AuditLog from './pages/Audit/AuditLog';
import SettingsPage from './pages/Settings/SettingsPage';
import AboutPage from './pages/About/AboutPage';
import HelpPage from './pages/HelpAssistant/HelpPage';

function App() {
  const [loading, setLoading] = useState(true);

  const handleLoadingComplete = () => {
    setLoading(false);
  };

  return (
    <BrowserRouter>
      <AnimatePresence mode="wait">
        {loading ? (
          <LoadingScreen key="loading" onComplete={handleLoadingComplete} />
        ) : (
          <Routes>
            <Route path="/" element={<LandingPage />} />
            <Route path="/app" element={<AppLayout />}>
              <Route index element={<Navigate to="/dashboard" replace />} />
            </Route>
            <Route element={<AppLayout />}>
              <Route path="/dashboard" element={<Dashboard />} />
              <Route path="/help" element={<HelpPage />} />
              <Route path="/translate-image" element={<UploadCenter />} />
              <Route path="/translate-pdf" element={<TranslatePDF />} />
              <Route path="/translate-text" element={<TranslateText />} />
              <Route path="/ocr-sandbox" element={<OCRSandbox />} />
              <Route path="/result" element={<TranslationResult />} />
              <Route path="/history" element={<HistoryPage />} />
              <Route path="/analytics" element={<Analytics />} />
              <Route path="/knowledge-base" element={<KnowledgeBase />} />
              <Route path="/ner" element={<NERPage />} />
              <Route path="/health" element={<SystemHealth />} />
              <Route path="/audit" element={<AuditLog />} />
              <Route path="/settings" element={<SettingsPage />} />
              <Route path="/about" element={<AboutPage />} />
            </Route>
          </Routes>
        )}
      </AnimatePresence>
    </BrowserRouter>
  );
}

export default App;
