import React, { useState } from 'react';
import axios from 'axios';

function ResumeUploader() {
  const [file, setFile] = useState(null);
  const [text, setText] = useState('');
  const [status, setStatus] = useState('');

  const handleUpload = async () => {
    if (!file) return alert("Please select a file first.");

    const formData = new FormData();
    formData.append("file", file);

    try {
      setStatus("Uploading...");
      const res = await axios.post("http://localhost:8000/upload-resume/", formData);
      setText(res.data?.extracted_text || '');
      setStatus("Upload successful.");
    } catch (err) {
      console.error(err);
      setStatus("Upload failed.");
    }
  };

  const handleAnalyze = async () => {
    if (!file) return alert("Please select a file first.");

    const formData = new FormData();
    formData.append("file", file);

    try {
      setStatus("Analyzing...");
      const res = await axios.post("http://localhost:8000/analyze-resume/", formData);
      setText(res.data?.feedback || '');
      setStatus("Analysis complete.");
    } catch (err) {
      console.error(err);
      setStatus("Analysis failed.");
    }
  };

  return (
    <div style={{ marginTop: '30px' }}>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload} style={{ marginLeft: '10px' }}>Upload</button>
      <button onClick={handleAnalyze} style={{ marginLeft: '10px' }}>Analyze</button>

      {status && <p style={{ color: '#555' }}>{status}</p>}
      {text && (
        <div style={{ marginTop: "20px", border: "1px solid #ccc", padding: "10px" }}>
          <h3>Result:</h3>
          <pre>{text}</pre>
        </div>
      )}
    </div>
  );
}

export default ResumeUploader;
