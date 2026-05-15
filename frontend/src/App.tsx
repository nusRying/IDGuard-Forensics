import React, { useState, useRef } from 'react';
import axios from 'axios';
import { Shield, Upload, FileText, CheckCircle, AlertTriangle, XCircle, Search, RefreshCcw } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

interface VerificationResult {
  filename: string;
  takenFromScreen: { result: boolean; percentageOfConfidence: number };
  takenFromPrintPaper: { result: boolean; percentageOfConfidence: number };
  strangeElementsSuperimposed: { result: boolean; percentageOfConfidence: number };
  alteredByAi: { result: boolean; percentageOfConfidence: number };
  takenInRealLife: { result: boolean; percentageOfConfidence: number };
  overallTrustScore: number;
}

export default function App() {
  const [file, setFile] = useState<File | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<VerificationResult | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  // Admin Dashboard State
  const [activeTab, setActiveTab] = useState<'verify' | 'admin'>('verify');
  const [adminLoading, setAdminLoading] = useState(false);
  const [adminMessage, setAdminMessage] = useState<string | null>(null);
  const [calibrateDir, setCalibrateDir] = useState('');
  const [trainGenuineDir, setTrainGenuineDir] = useState('');
  const [trainSpoofDir, setTrainSpoofDir] = useState('');
  const [settings, setSettings] = useState<any>(null);

  const fetchSettings = async () => {
    try {
      const res = await axios.get('http://localhost:8000/admin/settings');
      setSettings(res.data);
    } catch (e) {
      console.error(e);
    }
  };

  React.useEffect(() => {
    if (activeTab === 'admin') {
      fetchSettings();
    }
  }, [activeTab]);

  const handleUpload = async (selectedFile: File) => {
    setFile(selectedFile);
    setPreview(URL.createObjectURL(selectedFile));
    setLoading(true);
    setResult(null);

    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
      const response = await axios.post('http://localhost:8000/verify', formData);
      // Calculate overall trust score for UI
      const data = response.data;
      const overall = Math.max(0, 100 - (data.takenFromScreen.percentageOfConfidence * 0.2 + 
                                     data.takenFromPrintPaper.percentageOfConfidence * 0.2 + 
                                     data.strangeElementsSuperimposed.percentageOfConfidence * 0.3 + 
                                     data.alteredByAi.percentageOfConfidence * 0.3));
      
      setResult({ ...data, overallTrustScore: Math.round(overall) });
    } catch (error) {
      console.error("Verification failed", error);
      alert("Error connecting to verification server.");
    } finally {
      setLoading(false);
    }
  };

  const onFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      handleUpload(e.target.files[0]);
    }
  };

  const handleCalibrate = async () => {
    if (!calibrateDir) return;
    setAdminLoading(true); setAdminMessage(null);
    try {
      const res = await axios.post('http://localhost:8000/admin/calibrate', { directory_path: calibrateDir });
      setAdminMessage(res.data.message);
      fetchSettings();
    } catch (e: any) {
      setAdminMessage("Error: " + (e.response?.data?.detail || e.message));
    }
    setAdminLoading(false);
  };

  const handleTrain = async () => {
    if (!trainGenuineDir || !trainSpoofDir) return;
    setAdminLoading(true); setAdminMessage(null);
    try {
      const res = await axios.post('http://localhost:8000/admin/train', { genuine_dir: trainGenuineDir, spoof_dir: trainSpoofDir });
      setAdminMessage(res.data.message);
      fetchSettings();
    } catch (e: any) {
      setAdminMessage("Error: " + (e.response?.data?.detail || e.message));
    }
    setAdminLoading(false);
  };

  const getStatus = (conf: number, inverse = false) => {
    const score = inverse ? 100 - conf : conf;
    if (score < 15) return { label: "Clean", class: "status-clean", icon: CheckCircle };
    if (score < 40) return { label: "Suspicious", class: "status-suspicious", icon: AlertTriangle };
    return { label: "Fraud", class: "status-fraud", icon: XCircle };
  };

  return (
    <div className="dashboard-container">
      <header className="header">
        <div className="logo-area">
          <div className="logo-icon">
            <Shield size={24} color="white" />
          </div>
          <div>
            <h1 style={{ fontSize: '1.25rem', fontWeight: 600 }}>IDGuard Forensics</h1>
            <p style={{ fontSize: '0.75rem', color: 'var(--text-secondary)' }}>Proprietary Authenticity Engine</p>
          </div>
        </div>
        <div style={{ display: 'flex', gap: '1rem', background: 'var(--card-bg)', padding: '0.25rem', borderRadius: '8px' }}>
          <button className={`button ${activeTab === 'verify' ? '' : 'button-secondary'}`} style={{background: activeTab === 'verify' ? 'var(--accent)' : 'transparent', border: 'none'}} onClick={() => setActiveTab('verify')}>
            Verification
          </button>
          <button className={`button ${activeTab === 'admin' ? '' : 'button-secondary'}`} style={{background: activeTab === 'admin' ? 'var(--accent)' : 'transparent', border: 'none'}} onClick={() => setActiveTab('admin')}>
            Settings & Training
          </button>
        </div>
      </header>

      <main className="main-grid">
        {activeTab === 'verify' ? (
          <>
            <section>
              <div className="card" style={{ minHeight: '400px', display: 'flex', flexFlow: 'column' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
                    <h2 style={{ fontSize: '1.1rem' }}>Document Analysis</h2>
                    <button className="button" style={{ padding: '0.5rem 1rem', fontSize: '0.8rem' }} onClick={() => fileInputRef.current?.click()}>
                        <Upload size={14} style={{ marginRight: '6px', verticalAlign: 'middle' }} /> New Scan
                    </button>
                </div>
                
                {!preview ? (
                  <div className="upload-zone" onClick={() => fileInputRef.current?.click()}>
                    <Upload size={48} color="var(--accent)" style={{ marginBottom: '1rem' }} />
                    <h3>Drop ID document here</h3>
                    <p style={{ color: 'var(--text-secondary)', marginTop: '0.5rem' }}>PNG, JPG or JPEG up to 10MB</p>
                  </div>
                ) : (
                  <div style={{ position: 'relative', flex: 1, borderRadius: '12px', overflow: 'hidden', background: '#000' }}>
                    <img src={preview} style={{ width: '100%', height: '100%', objectFit: 'contain' }} />
                    {loading && (
                      <div style={{ position: 'absolute', inset: 0, background: 'rgba(0,0,0,0.7)', display: 'flex', flexFlow: 'column', alignItems: 'center', justifyContent: 'center' }}>
                        <motion.div animate={{ rotate: 360 }} transition={{ repeat: Infinity, duration: 1 }}>
                          <RefreshCcw size={48} color="var(--accent)" />
                        </motion.div>
                        <p style={{ marginTop: '1rem', fontWeight: 500 }}>Scanning Forensic Markers...</p>
                      </div>
                    )}
                  </div>
                )}

                <input type="file" ref={fileInputRef} onChange={onFileChange} style={{ display: 'none' }} accept="image/*" />
              </div>

              <AnimatePresence>
                {result && (
                  <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} className="filter-grid">
                    <FilterItem title="Digital Screen" conf={result.takenFromScreen.percentageOfConfidence} desc="FFT Moiré Analysis" />
                    <FilterItem title="Printed Media" conf={result.takenFromPrintPaper.percentageOfConfidence} desc="LBP Halftone Check" />
                    <FilterItem title="Superimposed" conf={result.strangeElementsSuperimposed.percentageOfConfidence} desc="ELA & Illumination" />
                    <FilterItem title="AI Alteration" conf={result.alteredByAi.percentageOfConfidence} desc="GAN Artifact Detection" />
                    <FilterItem title="Live Interaction" conf={result.takenInRealLife.percentageOfConfidence} desc="YOLOv8 Context Check" inverse />
                  </motion.div>
                )}
              </AnimatePresence>
            </section>

            <aside>
              <div className="card">
                <h2 style={{ marginBottom: '1.5rem', fontSize: '1.1rem' }}>Integrity Report</h2>
                {result ? (
                  <div style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: '3rem', fontWeight: 700, color: result.status === 'PASS' ? 'var(--success)' : result.status === 'REVIEW' ? 'var(--warning)' : 'var(--danger)' }}>
                      {result.overallTrustScore}%
                    </div>
                    <p style={{ fontSize: '0.875rem', color: 'var(--text-secondary)' }}>Overall Trust Score</p>
                    
                    <div style={{ marginTop: '2rem', textAlign: 'left' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                        <span style={{ fontSize: '0.875rem' }}>Decision</span>
                        <span style={{ fontWeight: 600, color: result.status === 'PASS' ? 'var(--success)' : result.status === 'REVIEW' ? 'var(--warning)' : 'var(--danger)' }}>
                          {result.status}
                        </span>
                      </div>
                      <div style={{ width: '100%', height: '4px', background: 'var(--border)', borderRadius: '2px' }}>
                        <motion.div initial={{ width: 0 }} animate={{ width: `${result.overallTrustScore}%` }} style={{ height: '100%', background: result.status === 'PASS' ? 'var(--success)' : result.status === 'REVIEW' ? 'var(--warning)' : 'var(--danger)', borderRadius: '2px' }} />
                      </div>
                    </div>
                  </div>
                ) : (
                  <div style={{ color: 'var(--text-secondary)', textAlign: 'center', padding: '2rem 0' }}>
                    <FileText size={48} style={{ opacity: 0.2, marginBottom: '1rem' }} />
                    <p>Upload a document to generate report</p>
                  </div>
                )}
              </div>
            </aside>
          </>
        ) : (
          <section style={{ gridColumn: '1 / -1' }}>
            <div className="card">
              <h2 style={{ marginBottom: '1.5rem', fontSize: '1.1rem' }}>Engine Settings & Machine Learning</h2>
              
              {adminMessage && (
                <div style={{ padding: '1rem', background: 'rgba(255,255,255,0.1)', borderRadius: '8px', marginBottom: '1.5rem', borderLeft: '4px solid var(--accent)' }}>
                  {adminMessage}
                </div>
              )}

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '2rem' }}>
                {/* Auto Calibration */}
                <div>
                  <h3 style={{ fontSize: '1rem', marginBottom: '1rem', display: 'flex', alignItems: 'center' }}><Search size={18} style={{ marginRight: '8px' }} /> Auto Calibration</h3>
                  <p style={{ fontSize: '0.8rem', color: 'var(--text-secondary)', marginBottom: '1rem' }}>Tune heuristic filters against a baseline of genuine IDs to reduce false positives.</p>
                  <input 
                    type="text" 
                    placeholder="Path to genuine ID folder (e.g. C:\dataset\genuine)" 
                    value={calibrateDir} 
                    onChange={e => setCalibrateDir(e.target.value)}
                    style={{ width: '100%', padding: '0.75rem', background: 'rgba(0,0,0,0.3)', border: '1px solid var(--border)', borderRadius: '6px', color: 'white', marginBottom: '1rem' }}
                  />
                  <button className="button" onClick={handleCalibrate} disabled={adminLoading}>
                    {adminLoading ? 'Processing...' : 'Run Auto-Calibration'}
                  </button>

                  <div style={{ marginTop: '2rem', padding: '1rem', background: 'rgba(0,0,0,0.2)', borderRadius: '8px' }}>
                    <h4 style={{ fontSize: '0.85rem', marginBottom: '0.5rem', color: 'var(--text-secondary)' }}>Current Multipliers</h4>
                    {settings ? (
                        <ul style={{ fontSize: '0.8rem', listStyle: 'none', padding: 0 }}>
                            <li>Screen Energy: {settings.SCREEN_ENERGY_MULTIPLIER}</li>
                            <li>Print Hist: {settings.PRINT_MAX_HIST_MULTIPLIER}</li>
                            <li>Tamper ELA: {settings.TAMPER_ELA_MULTIPLIER}</li>
                            <li>AI FFT: {settings.AI_FFT_MULTIPLIER}</li>
                        </ul>
                    ) : <p style={{fontSize: '0.8rem'}}>Loading...</p>}
                  </div>
                </div>

                {/* ML Training */}
                <div>
                  <h3 style={{ fontSize: '1rem', marginBottom: '1rem', display: 'flex', alignItems: 'center' }}><Shield size={18} style={{ marginRight: '8px' }} /> Train Custom Classifier</h3>
                  <p style={{ fontSize: '0.8rem', color: 'var(--text-secondary)', marginBottom: '1rem' }}>Train a Random Forest model to compute the Overall Trust Score instead of heuristics.</p>
                  <input 
                    type="text" 
                    placeholder="Path to GENUINE IDs folder" 
                    value={trainGenuineDir} 
                    onChange={e => setTrainGenuineDir(e.target.value)}
                    style={{ width: '100%', padding: '0.75rem', background: 'rgba(0,0,0,0.3)', border: '1px solid var(--border)', borderRadius: '6px', color: 'white', marginBottom: '0.5rem' }}
                  />
                  <input 
                    type="text" 
                    placeholder="Path to SPOOF/FRAUD IDs folder" 
                    value={trainSpoofDir} 
                    onChange={e => setTrainSpoofDir(e.target.value)}
                    style={{ width: '100%', padding: '0.75rem', background: 'rgba(0,0,0,0.3)', border: '1px solid var(--border)', borderRadius: '6px', color: 'white', marginBottom: '1rem' }}
                  />
                  <button className="button" onClick={handleTrain} disabled={adminLoading}>
                    {adminLoading ? 'Training...' : 'Train & Deploy Model'}
                  </button>

                  <div style={{ marginTop: '2rem', padding: '1rem', background: 'rgba(0,0,0,0.2)', borderRadius: '8px', border: settings?.MODEL_EXISTS ? '1px solid var(--success)' : '1px solid var(--border)' }}>
                     <h4 style={{ fontSize: '0.85rem', marginBottom: '0.5rem', color: 'var(--text-secondary)' }}>Model Status</h4>
                     {settings?.MODEL_EXISTS ? (
                         <div style={{ display: 'flex', alignItems: 'center', color: 'var(--success)', fontSize: '0.9rem' }}>
                             <CheckCircle size={16} style={{ marginRight: '8px' }} /> ML Classifier Active
                         </div>
                     ) : (
                         <div style={{ display: 'flex', alignItems: 'center', color: 'var(--text-secondary)', fontSize: '0.9rem' }}>
                             <AlertTriangle size={16} style={{ marginRight: '8px' }} /> Using Heuristic Fallback
                         </div>
                     )}
                  </div>
                </div>
              </div>
            </div>
          </section>
        )}
      </main>
    </div>
  );
}

function FilterItem({ title, conf, desc, inverse = false }: { title: string, conf: number, desc: string, inverse?: boolean }) {
  const score = inverse ? 100 - conf : conf;
  const status = score < 15 ? { label: "Clean", class: "status-clean", icon: CheckCircle } :
                 score < 40 ? { label: "Warning", class: "status-suspicious", icon: AlertTriangle } :
                              { label: "Fraud", class: "status-fraud", icon: XCircle };

  return (
    <div className="filter-item">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '1rem' }}>
        <div>
          <h4 style={{ fontSize: '0.9rem', fontWeight: 600 }}>{title}</h4>
          <p style={{ fontSize: '0.7rem', color: 'var(--text-secondary)' }}>{desc}</p>
        </div>
        <status.icon size={18} className={status.class.split('-')[1]} />
      </div>
      <div className={`status-badge ${status.class}`}>{status.label}</div>
    </div>
  );
}
