import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, '..');
const wwwDir = path.join(rootDir, 'www');

const FILES_TO_COPY = [
  'index.html',
  'manifest.json',
  'icon.svg',
  'PRIVACY_POLICY.html',
  '50s_futuristic_car_-_packard_hawk.glb',
  'generic_passenger_car_pack.glb',
  'realistic_road_highway_gameready.glb',
  'buildings.glb'
];

if (!fs.existsSync(wwwDir)) {
  fs.mkdirSync(wwwDir, { recursive: true });
}

let totalBytes = 0;
for (const file of FILES_TO_COPY) {
  const src = path.join(rootDir, file);
  const dest = path.join(wwwDir, file);
  if (fs.existsSync(src)) {
    fs.copyFileSync(src, dest);
    const size = fs.statSync(dest).size;
    totalBytes += size;
    console.log(`Copied ${file} (${(size / (1024 * 1024)).toFixed(2)} MB)`);
  } else {
    console.warn(`Skipped missing file: ${file}`);
  }
}

console.log(`\n✅ www/ ready! Total Play Store Web Bundle: ${(totalBytes / (1024 * 1024)).toFixed(2)} MB`);
