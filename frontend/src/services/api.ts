export const predictPlant = async (file: File) => {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch("http://127.0.0.1:8000/predict", {
    method: "POST",
    body: formData,
  });

  const data = await response.json();

  console.log("🔥 BACKEND RESPONSE:", data); // IMPORTANT

  return data;
};