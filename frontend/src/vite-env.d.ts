/// <reference types="vite/client" />

interface ImportMetaEnv {
  readonly VITE_API_URL?: string;
  // Aquí puedes agregar más variables de entorno en el futuro
  // readonly VITE_OTRA_VARIABLE?: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}

