import React from "react";

export default function ImportProgress({ progress = 0 }) {
  return (
    <div style={{ marginTop: "10px", width: "100%", background: "#eee", borderRadius: "4px" }}>
      <div
        style={{
          width: `${progress}%`,
          background: "#4caf50",
          height: "10px",
          borderRadius: "4px",
          transition: "width 0.3s",
        }}
      />
    </div>
  );
}
