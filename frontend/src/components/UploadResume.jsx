// src/components/UploadResume.jsx
import React, { useState } from 'react';
import axios from 'axios';

const UploadResume = () => {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState('');
  const [analysisResult, setAnalysisResult] = useState('');

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setAnalysisResult('');
    setStatus('');
  };

  const handleUploadAndAnalyze = async () => {
    if (!file) {
      alert('Please select a file first.');
      return;
    }

    const formData = new FormData();
    formData.append('file', file);

    try {
      setStatus('Uploading and analyzing...');
      const res = await axios.post('http://localhost:8000/analyze-resume/', formData);

      if (res.data?.feedback) {
        setAnalysisResult(res.data.feedback);
        setStatus('Analysis complete.');
      } else {
        setStatus('No feedback received.');
      }
    } catch (error) {
      console.error('Error during analysis:', error);
      setStatus('Error during analysis.');
    }
  };

  return (
    <div>
      <h2>Upload Resume</h2>
      <input type="file" accept=".pdf,.docx" onChange={handleFileChange} />
      <button onClick={handleUploadAndAnalyze} style={{ marginLeft: '10px' }}>Analyze Resume</button>

      {status && <p style={{ marginTop: '10px' }}>{status}</p>}

      {analysisResult && (
        <div style={{ marginTop: '20px', background: '#f4f4f4', padding: '10px', borderRadius: '5px' }}>
          <h3>Analysis Result:</h3>
          <pre>{analysisResult}</pre>
        </div>
      )}
    </div>
  );
};

export default UploadResume;
