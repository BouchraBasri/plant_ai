"use client";

import { useState } from "react";
import usePredict from "../hooks/usePrediction";
import { useRouter } from "next/navigation";

export default function Home() {
  const [file, setFile] = useState<File | null>(null);
  const { analyze, loading } = usePredict();
  const router = useRouter();

  const handleAnalyze = async () => {
    if (!file) return;

    const res = await analyze(file);

    if (res) {
      router.push(
        `/result?disease=${res.disease}&confidence=${res.confidence}`
      );
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-green-200 flex items-center justify-center p-4">
      <div className="w-full max-w-md bg-white rounded-2xl shadow-xl p-6 text-center">

        {/* 🌿 Title */}
        <h1 className="text-3xl font-bold text-green-700">
          🌿 كاشف أمراض النباتات
        </h1>

        <p className="text-gray-500 mt-2">
          صوّر ولا حمّل صورة ديال النبتة وغادي نحللوها ليك
        </p>

        {/* Gallery */}
        <div className="mt-6 space-y-3">

          {/* 🖼 Gallery */}
          <input
            type="file"
            accept="image/*"
            onChange={(e) => setFile(e.target.files?.[0] || null)}
            className="hidden"
            id="galleryInput"
          />

          <label
            htmlFor="galleryInput"
            className="block w-full border border-green-600 text-green-600 py-3 rounded-xl font-semibold cursor-pointer"
          >
            🖼 حمّل صورة
          </label>
        </div>

        {/* 🖼 Preview */}
        {file && (
          <div className="mt-4">
            <img
              src={URL.createObjectURL(file)}
              alt="preview"
              className="w-full h-48 object-cover rounded-xl"
            />
            <p className="text-sm text-gray-600 mt-2">
              الصورة المختارة: {file.name}
            </p>
          </div>
        )}

        {/* 🔍 Analyze */}
        <button
          onClick={handleAnalyze}
          disabled={!file || loading}
          className="mt-6 w-full bg-green-700 text-white py-3 rounded-xl font-semibold hover:bg-green-800 transition disabled:opacity-50"
        >
          {loading ? "كنحللو..." : "🔍 حلل النبتة"}
        </button>

      </div>
    </div>
  );
}