export const getDarijaMessage = (disease: string, confidence: number) => {
  const percent = Math.round(confidence * 100);

  if (percent > 90) {
    return `انتباه ⚠️ المرض هو ${disease} بنسبة ${percent} في المية. خاص تدخل سريع لإنقاذ النبات.`;
  }

  if (percent > 60) {
    return `كاين احتمال أن النبات فيه ${disease} بنسبة ${percent} في المية. راقب الوضع مزيان.`;
  }

  return `النبتة غالباً سليمة. النتيجة هي ${disease} بنسبة ${percent} في المية.`;
};