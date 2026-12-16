import { defineConfig } from 'vite';
export default defineConfig({server:{proxy:{'/api':'http://localhost:8080','/assets/uploads':'http://localhost:8080'}},build:{chunkSizeWarningLimit:2500}});
