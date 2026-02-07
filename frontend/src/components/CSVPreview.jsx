import React from "react";

export default function CSVPreview({ data = [] }) {
  if (!Array.isArray(data) || data.length === 0) {
    return <p style={{ color: "#777" }}>No CSV data to preview</p>;
  }

  const headers = Object.keys(data[0] || {});

  return (
    <div style={{ overflowX: "auto", marginTop: "20px" }}>
      <table border="1" cellPadding="8" style={{ borderCollapse: "collapse", width: "100%" }}>
        <thead style={{ background: "#f0f0f0" }}>
          <tr>
            {headers.map((h) => (
              <th key={h}>{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {data.slice(0, 10).map((row, idx) => (
            <tr key={idx}>
              {headers.map((h) => (
                <td key={h}>{row[h]}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
      <p style={{ marginTop: "10px", fontSize: "12px", color: "#555" }}>
        Showing first 10 rows
      </p>
    </div>
  );
}
