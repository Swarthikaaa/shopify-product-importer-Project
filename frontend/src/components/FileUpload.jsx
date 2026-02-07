import React, { useState } from "react";
import { importProducts } from "../api/importAPI";
import Papa from "papaparse";
import CSVPreview from "./CSVPreview";
import ImportProgress from "./ImportProgress";
import ImportSummary from "./ImportSummary";

export default function FileUpload() {
  const [file, setFile] = useState(null);
  const [previewData, setPreviewData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [progress, setProgress] = useState(0);
  const [summary, setSummary] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (!selectedFile) return;

    setFile(selectedFile);

    // CSV preview
    if (selectedFile.name.toLowerCase().endsWith(".csv")) {
      Papa.parse(selectedFile, {
        header: true,
        skipEmptyLines: true,
        complete: (results) => {
          setPreviewData(Array.isArray(results.data) ? results.data : []);
        },
      });
    } else {
      setPreviewData([]);
    }

    setSummary(null);
    setProgress(0);
  };

  const handleUpload = async () => {
    if (!file) return alert("Please select a file");

    try {
      setLoading(true);
      setProgress(20);

      const data = await importProducts(file);

      setProgress(100);
      setSummary(data);
    } catch (err) {
      alert(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <input
        type="file"
        accept=".csv,.xlsx,.xls"
        onChange={handleFileChange}
      />
      <button onClick={handleUpload} disabled={!file || loading}>
        {loading ? "Uploading..." : "Upload & Import"}
      </button>

      {loading && <ImportProgress progress={progress} />}
      {previewData.length > 0 && <CSVPreview data={previewData} />}
      {summary && <ImportSummary summary={summary} />}
    </div>
  );
}
