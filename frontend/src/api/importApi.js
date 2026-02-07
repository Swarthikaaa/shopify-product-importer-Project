import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
  timeout: 30000,
});

export const importProducts = async (file) => {
  const formData = new FormData();
  formData.append("file", file);

  try {
    const response = await api.post("/import/products", formData);
    return response.data;
  } catch (err) {
    throw new Error(
      err.response?.data?.detail || err.message || "Import failed"
    );
  }
};
