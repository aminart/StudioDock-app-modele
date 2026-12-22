import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// En développement (npm run dev), l'API est celle du serveur Python lancé à côté : python backend/launcher.py
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    // changeOrigin: false garde l'adresse d'origine : sinon le serveur prend l'interface pour un autre site (403)
    proxy: {
      "/api": { target: "http://127.0.0.1:8090", changeOrigin: false },
      "/health": { target: "http://127.0.0.1:8090", changeOrigin: false },
    },
  },
});
