import { useState } from "react";
import { predictPlant } from "../services/api";

export default function usePredict() {
  const [loading, setLoading] = useState(false);

  const analyze = async (file: File) => {
    setLoading(true);

    try {
      const data = await predictPlant(file);

      const result = {
        disease: data.disease || data.prediction,
        confidence: data.confidence || data.score,
      };

      return result; // 👈 IMPORTANT (we return it now)
    } catch (err) {
      console.error(err);
      return null;
    } finally {
      setLoading(false);
    }
  };

  return { analyze, loading };
}