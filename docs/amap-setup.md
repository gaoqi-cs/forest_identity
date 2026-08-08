# AMap web map setup

1. Copy `frontend/.env.local.example` to `frontend/.env.local`.
2. Set `VITE_AMAP_KEY` to the Web JS API key created in the AMap console.
3. Restart the Vite development server.

The key is loaded by the browser because this is a Web JS API integration.
Keep it out of Git and restrict its allowed domains in the AMap console before deployment.
When no `VITE_AMAP_KEY` is configured, the application automatically falls back to Leaflet with OpenStreetMap tiles.
