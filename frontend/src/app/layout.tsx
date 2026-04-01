import "./globals.css"; // 👈 MUST EXIST

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="ar">
      <head>
        <link rel="manifest" href="/manifest.json" />
        <meta name="theme-color" content="#16a34a" />
      </head>
      <body>{children}</body>
    </html>
  );
}

export const metadata = {
  title: "Plant AI",
  description: "كاشف أمراض النباتات",
  manifest: "/manifest.json",
};
