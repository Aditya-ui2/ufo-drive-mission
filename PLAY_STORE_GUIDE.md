# Google Play Console Upload & AdMob Setup Guide (UFO Drive Mission)

Aapka game ab **Google Play Store + AdMob** ke liye structured ho chuka hai. Niche exact steps diye hain ki ab kya ready hai aur console par `.aab` upload karne ke liye aapko aakhri 3 steps kya karne hain.

---

## 1. Ad Placements Jo Game Me Lagaye Gaye Hain (`index.html`)

1. **Top Banner Ad (Hamesha Top Pe):**
   - Screen ke bilkul upar `56px` ka dedicated **Ad Safe Zone** (`#top-banner-ad-slot`) banaya gaya hai.
   - Pura Game HUD (`DISTANCE`, `SCORE`, `SHIELD INTEGRITY`, `CAM`, `SOUND`) aur Game Over screen uske **niche** shift kar diye gaye hain — isliye Top Banner Ad kabhi bhi kisi score ya number ko overlap nahi karega.
   - Bottom pe `NITRO BOOST` aur `KM/H` speedometer ko bhi touch buttons (`GAS`, `BRAKE`, `NITRO`, `◀`, `▶`) ke **upar** shift kiya gaya hai taaki mobile pe bhi koi overlap na ho.
2. **Har 3rd Accident (Crash) Par 1 Interstitial Ad:**
   - Har car crash pe `crashCount` badhta hai (`localStorage` me saved).
   - Jaise hi `3rd, 6th, 9th...` accident hota hai (`crashCount % 3 === 0`), 1 full-screen **Interstitial Ad** chalta hai.
3. **Watch Ad To Continue (Rewarded Video Ad):**
   - Har crash ke baad player chahe to **WATCH AD TO CONTINUE** daba kar Rewarded Ad dekh sakta hai aur same score/distance se 100% shield ke saath wahi se race continue kar sakta hai.

---

## 2. Apne Live AdMob IDs Kahan Lagane Hain?

Testing ke liye abhi Google ke **Official Test IDs** dale hue hain (taaki aapka AdMob account test karte waqt ban na ho).
Play Store par Live dalne se pehle:

1. **Google AdMob** (`admob.google.com`) me jaakar ek Android App banayein aur 3 Ad Units banayein:
   - **Banner**
   - **Interstitial**
   - **Rewarded**
2. `index.html` me `ADMOB_CONFIG` (line ~882) already aapke live IDs se updated hai:
   ```js
   const ADMOB_CONFIG = {
     IS_TESTING: false,
     BANNER_AD_ID: 'ca-app-pub-7460079357342589/8513078395',
     INTERSTITIAL_AD_ID: 'ca-app-pub-7460079357342589/2502203810',
     REWARDED_AD_ID: 'ca-app-pub-7460079357342589/8854336669',
     CRASHES_PER_INTERSTITIAL: 3
   };
   ```
3. Android project ke `android/app/src/main/AndroidManifest.xml` me apna **AdMob App ID** dalein:
   ```xml
   <meta-data
       android:name="com.google.android.gms.ads.APPLICATION_ID"
       android:value="ca-app-pub-7460079357342589~3207734649"/>
   ```

---

## 3. Android App Bundle (`.aab`) Banane Ke Steps

Google Play Console sirf signed **`.aab`** file accept karta hai. Is Mac par abhi Android Studio / Gradle SDK install nahi hai, isliye build karne ke liye:

1. **Android Studio Install Karein** (developer.android.com/studio).
2. Terminal me project folder (`/Users/adityapratapsinghrathore/Desktop/game1`) me run karein:
   ```bash
   npm install
   npm run sync:web
   npx cap add android
   npx cap sync android
   npx cap open android
   ```
3. Android Studio khulne ke baad check karein:
   - `AndroidManifest.xml` me `INTERNET`, `com.google.android.gms.permission.AD_ID`, `screenOrientation="landscape"`, aur AdMob `APPLICATION_ID` add ho.
   - `build.gradle` me `targetSdk = 35`, `versionCode = 1`, `versionName = "1.0.0"`.
4. Android Studio menu me jaayein:
   - **Build -> Generate Signed Bundle / APK -> Android App Bundle**
   - Apna Keystore `.jks` banayein (password safe rakhein — Play Store updates ke liye zaroori hota hai!)
   - `release` build select karein -> `app-release.aab` file generate ho jayegi (~95 MB).

---

## 4. Google Play Console Checklist

- **App Format:** `app-release.aab` upload karein (Production ya Closed Testing track me).
- **Privacy Policy URL:** `PRIVACY_POLICY.html` ko GitHub Pages / Netlify / apni site pe host karke uska link Play Console ke *App Content -> Privacy Policy* me dalein (AdMob ke liye compulsory hai).
- **Ads Declaration:** *Yes, my app contains ads* select karein.
- **Data Safety Form:**
  - *Does your app collect or share any of the required user data types?* -> **Yes**
  - Select **Device or other IDs** (Advertising ID — Collected & Shared for Advertising/Marketing by Google AdMob SDK).
- **Store Graphics:**
  - App Icon: `512 x 512` PNG (`icon.svg` ko export kar sakte hain)
  - Feature Graphic: `1024 x 500` PNG
  - Screenshots: Kam se kam 2 landscape screenshots (`16:9`) game chalte hue.
