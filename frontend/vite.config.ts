import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5174,
    strictPort: true,
    // The API is reached through this server, so it needs no CORS rules.
    proxy: { "/api": "http://127.0.0.1:8009" },
  },
});
