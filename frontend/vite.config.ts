import { fileURLToPath, URL } from 'node:url'

import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import vueJsx from '@vitejs/plugin-vue-jsx'
import vueDevTools from 'vite-plugin-vue-devtools'

// https://vite.dev/config/
export default defineConfig({
  plugins: [
    vue(),
    vueJsx(),
    vueDevTools(),
  ],
  server: {
    proxy: {
      // 所有 /analysis 前缀的请求都会代理到 Django
      '/analysis': {
        target: 'http://127.0.0.1:8000',  // Django 地址
        changeOrigin: true,
        secure: false,
        rewrite: (path) => path.replace(/^\/analysis/, '/analysis'),
      },
    },
  },
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    },
  },
})
