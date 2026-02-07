import React from "react";
import FileUpload from "../components/FileUpload";

export default function ImportPage() {
  return (
    <div style={{ padding: "20px" }}>
      <h1>Shopify Product Importer</h1>
      <FileUpload />
    </div>
  );
}
