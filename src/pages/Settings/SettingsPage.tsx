import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Moon, Sun, Monitor, Globe, Download, Shield, Cpu, Save, CheckCircle } from 'lucide-react';

const SettingsPage: React.FC = () => {
  const [theme, setTheme] = useState<'dark' | 'light' | 'auto'>('dark');
  const [exportFormat, setExportFormat] = useState('json');
  const [ocrEngine, setOCREngine] = useState('paddleocr');
  const [translationModel, setTranslationModel] = useState('indicTrans2');
  const [securityMode, setSecurityMode] = useState('strict');
  const [saved, setSaved] = useState(false);

  const handleSave = () => {
    setSaved(true);
    setTimeout(() => setSaved(false), 2000);
  };

  const Section: React.FC<{ title: string; icon: React.ReactNode; children: React.ReactNode }> = ({ title, icon, children }) => (
    <div className="glass-card p-5 space-y-4">
      <div className="flex items-center gap-2 pb-3 border-b border-sentinel-border">
        <span className="text-sentinel-primary">{icon}</span>
        <h2 className="text-sm font-semibold text-sentinel-text">{title}</h2>
      </div>
      {children}
    </div>
  );

  const Row: React.FC<{ label: string; desc?: string; children: React.ReactNode }> = ({ label, desc, children }) => (
    <div className="flex items-center justify-between gap-4">
      <div>
        <p className="text-sm text-sentinel-text">{label}</p>
        {desc && <p className="text-xs text-sentinel-textMuted mt-0.5">{desc}</p>}
      </div>
      <div className="flex-shrink-0">{children}</div>
    </div>
  );

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-5 max-w-3xl"
    >
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-display font-bold text-sentinel-text">Settings</h1>
          <p className="text-sm text-sentinel-textMuted mt-0.5">Platform configuration and preferences</p>
        </div>
        <motion.button
          whileHover={{ scale: 1.03 }}
          whileTap={{ scale: 0.97 }}
          onClick={handleSave}
          className="btn-primary flex items-center gap-2"
        >
          {saved ? <><CheckCircle size={16} /> Saved!</> : <><Save size={16} /> Save Settings</>}
        </motion.button>
      </div>

      {/* Appearance */}
      <Section title="Appearance" icon={<Moon size={16} />}>
        <Row label="Theme" desc="Select color scheme for the interface">
          <div className="flex gap-2">
            {(['dark', 'light', 'auto'] as const).map(t => (
              <button
                key={t}
                onClick={() => setTheme(t)}
                className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs capitalize transition-all ${
                  theme === t ? 'bg-sentinel-primary text-sentinel-bg font-bold' : 'btn-ghost'
                }`}
              >
                {t === 'dark' ? <Moon size={12} /> : t === 'light' ? <Sun size={12} /> : <Monitor size={12} />}
                {t}
              </button>
            ))}
          </div>
        </Row>
        <Row label="Language" desc="Interface display language">
          <select className="glass-select text-sm" style={{ width: 160 }}>
            <option>English</option>
            <option>Hindi</option>
            <option>Tamil</option>
          </select>
        </Row>
      </Section>

      {/* OCR Settings */}
      <Section title="OCR Settings" icon={<Cpu size={16} />}>
        <Row label="OCR Engine" desc="Primary character recognition engine">
          <select
            value={ocrEngine}
            onChange={e => setOCREngine(e.target.value)}
            className="glass-select text-sm"
            style={{ width: 200 }}
          >
            <option value="paddleocr">PaddleOCR v2.7 (Recommended)</option>
            <option value="tesseract">Tesseract v5</option>
          </select>
        </Row>
        <Row label="Confidence Threshold" desc="Minimum confidence to accept OCR result">
          <div className="flex items-center gap-3">
            <input type="range" min={50} max={99} defaultValue={75} className="w-28" />
            <span className="text-xs font-mono text-sentinel-primary w-8">75%</span>
          </div>
        </Row>
        <Row label="Enable Preprocessing" desc="Auto-deskew, denoise, and contrast enhancement">
          <label className="relative inline-flex items-center cursor-pointer">
            <input type="checkbox" defaultChecked className="sr-only peer" />
            <div className="w-10 h-5 rounded-full peer peer-checked:bg-sentinel-primary bg-sentinel-muted after:absolute after:top-0.5 after:left-0.5 after:w-4 after:h-4 after:rounded-full after:bg-white after:transition-all peer-checked:after:translate-x-5" />
          </label>
        </Row>
      </Section>

      {/* Translation Settings */}
      <Section title="Translation Settings" icon={<Globe size={16} />}>
        <Row label="Primary Model" desc="Main AI translation model">
          <select
            value={translationModel}
            onChange={e => setTranslationModel(e.target.value)}
            className="glass-select text-sm"
            style={{ width: 200 }}
          >
            <option value="indicTrans2">IndicTrans2 (Recommended)</option>
            <option value="nllb">NLLB-200</option>
            <option value="gemma">Gemma 2B</option>
          </select>
        </Row>
        <Row label="Enable Translation Memory" desc="Cache and reuse previous translations">
          <label className="relative inline-flex items-center cursor-pointer">
            <input type="checkbox" defaultChecked className="sr-only peer" />
            <div className="w-10 h-5 rounded-full peer peer-checked:bg-sentinel-primary bg-sentinel-muted after:absolute after:top-0.5 after:left-0.5 after:w-4 after:h-4 after:rounded-full after:bg-white after:transition-all peer-checked:after:translate-x-5" />
          </label>
        </Row>
        <Row label="Context Enhancement" desc="Use Gemma 2B for post-translation quality boost">
          <label className="relative inline-flex items-center cursor-pointer">
            <input type="checkbox" defaultChecked className="sr-only peer" />
            <div className="w-10 h-5 rounded-full peer peer-checked:bg-sentinel-primary bg-sentinel-muted after:absolute after:top-0.5 after:left-0.5 after:w-4 after:h-4 after:rounded-full after:bg-white after:transition-all peer-checked:after:translate-x-5" />
          </label>
        </Row>
      </Section>

      {/* Export Settings */}
      <Section title="Export Format" icon={<Download size={16} />}>
        <Row label="Default Export Format" desc="Format used when downloading results">
          <div className="flex gap-2">
            {['txt', 'json', 'pdf'].map(f => (
              <button
                key={f}
                onClick={() => setExportFormat(f)}
                className={`px-3 py-1.5 rounded-lg text-xs uppercase font-bold transition-all ${
                  exportFormat === f
                    ? 'bg-sentinel-primary text-sentinel-bg'
                    : 'btn-ghost'
                }`}
              >
                {f}
              </button>
            ))}
          </div>
        </Row>
      </Section>

      {/* Security */}
      <Section title="Security Mode" icon={<Shield size={16} />}>
        <Row label="Security Mode" desc="Controls data handling and storage behavior">
          <select
            value={securityMode}
            onChange={e => setSecurityMode(e.target.value)}
            className="glass-select text-sm"
            style={{ width: 200 }}
          >
            <option value="strict">Strict — No persistence</option>
            <option value="standard">Standard — Session only</option>
            <option value="extended">Extended — 7-day retention</option>
          </select>
        </Row>
        <Row label="Audit Logging" desc="Log all operation metadata (no content)">
          <label className="relative inline-flex items-center cursor-pointer">
            <input type="checkbox" defaultChecked className="sr-only peer" />
            <div className="w-10 h-5 rounded-full peer peer-checked:bg-sentinel-primary bg-sentinel-muted after:absolute after:top-0.5 after:left-0.5 after:w-4 after:h-4 after:rounded-full after:bg-white after:transition-all peer-checked:after:translate-x-5" />
          </label>
        </Row>
        <Row label="Block Network Egress" desc="Prevent all outbound network connections">
          <label className="relative inline-flex items-center cursor-pointer">
            <input type="checkbox" defaultChecked className="sr-only peer" />
            <div className="w-10 h-5 rounded-full peer peer-checked:bg-sentinel-accent bg-sentinel-muted after:absolute after:top-0.5 after:left-0.5 after:w-4 after:h-4 after:rounded-full after:bg-white after:transition-all peer-checked:after:translate-x-5" />
          </label>
        </Row>
      </Section>
    </motion.div>
  );
};

export default SettingsPage;
