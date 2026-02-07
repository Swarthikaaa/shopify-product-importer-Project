import React from "react";

export default function ImportSummary({ summary }) {
  if (!summary) return null;

  const { created, updated, variants, errors } = summary;

  return (
    <div style={{ marginTop: "20px" }}>
      <h3>Import Summary</h3>
      <ul>
        <li>Products Created: {created}</li>
        <li>Products Updated: {updated}</li>
        <li>Variants Processed: {variants}</li>
        <li>
          Errors:
          {errors.length > 0 ? (
            <ul style={{ color: "red" }}>
              {errors.map((e, i) => (
                <li key={i}>{e}</li>
              ))}
            </ul>
          ) : (
            " None"
          )}
        </li>
      </ul>
    </div>
  );
}
