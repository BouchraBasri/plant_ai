"use client";

import { useSearchParams } from "next/navigation";
import Voice from "../../components/voice";
import { diseaseInfo } from "../../utils/diseaseInfo";

export default function ResultClient() {
  const params = useSearchParams();

  const diseaseRaw = params.get("disease") || "غير معروف";

  const disease = diseaseRaw.replace(/___/g, " ");

  const explanation =
    diseaseInfo[diseaseRaw] ||
    "ما قدرناش نفسرو هاد المرض دابا ولكن النبتة باينة مريضة";

  const isHealthy = disease.toLowerCase().includes("healthy");

  const treatmentAdvice = isHealthy
  ? "ما تحتاج حتى علاج 🌱"
  : "⚠️ الحالة خطيرة: خاصك تستعمل مبيد فطري أو تستاشر خبير فلاحي بسرعة";


  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-green-200 flex items-center justify-center p-4">

      <div className="w-full max-w-md bg-white rounded-2xl shadow-xl p-6 text-center">

        <div className={`text-2xl font-bold ${isHealthy ? "text-green-600" : "text-red-500"}`}>
          {isHealthy ? "🟢 النبتة مزيانة" : "🔴 النبتة مريضة"}
        </div>

        <div className="mt-4 text-xl font-semibold">
          {disease}
        </div>

        <div className="mt-4 bg-green-50 p-4 rounded-xl text-right">
          <p className="text-sm text-gray-700">🧠 الشرح:</p>
          <p className="mt-1 font-medium">{explanation}</p>
        </div>

        <div className="mt-4 bg-yellow-50 p-4 rounded-xl text-right">
          <p className="text-sm text-gray-700">💊 العلاج:</p>
          <p className="mt-1 font-medium">{treatmentAdvice}</p>
        </div>

        <div className="mt-6">
          <Voice text={`${treatmentAdvice}. ${explanation}`} />
        </div>

        <button
          onClick={() => (window.location.href = "/")}
          className="mt-6 text-green-600 font-medium"
        >
          ← رجع وحلل صورة أخرى
        </button>

      </div>
    </div>
  );
}