export default function Voice({ text }: { text: string }) {
  const handlePlay = async () => {
    try {
      const response = await fetch("http://127.0.0.1:8000/speak", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ text }),
      });

      const blob = await response.blob();
      const url = URL.createObjectURL(blob);

      const audio = new Audio(url);
      audio.play();
    } catch (error) {
      console.error("Voice error:", error);
    }
  };

  return (
    <button
      onClick={handlePlay}
      className="bg-green-500 text-white px-4 py-2 rounded-xl"
    >
      🔊 اسمع الشرح
    </button>
  );
}