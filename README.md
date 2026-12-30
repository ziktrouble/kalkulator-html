<svg xmlns="http://www.w3.org/2000/svg" width="600" height="700" viewBox="0 0 600 700">
  <defs>
    <radialGradient id="blue" cx="40%" cy="30%" r="75%">
      <stop offset="0%" stop-color="#55c8ff"/>
      <stop offset="100%" stop-color="#0874d1"/>
    </radialGradient>
    <radialGradient id="white" cx="50%" cy="35%" r="70%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#dceeff"/>
    </radialGradient>
    <radialGradient id="red" cx="35%" cy="25%" r="75%">
      <stop offset="0%" stop-color="#ff7777"/>
      <stop offset="100%" stop-color="#e60000"/>
    </radialGradient>
    <linearGradient id="bell" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fff176"/>
      <stop offset="100%" stop-color="#f5a000"/>
    </linearGradient>
  </defs>

  <!-- Ekor -->
  <path d="M435 425 C535 370 525 470 470 455 C535 455 535 555 440 520"
        fill="none" stroke="#086bc5" stroke-width="34"
        stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Badan -->
  <ellipse cx="300" cy="475" rx="145" ry="170" fill="url(#blue)"/>

  <!-- Perut putih -->
  <ellipse cx="300" cy="510" rx="104" ry="125" fill="url(#white)"/>

  <!-- Kaki -->
  <ellipse cx="215" cy="625" rx="76" ry="35" fill="#086bc5"/>
  <ellipse cx="385" cy="625" rx="76" ry="35" fill="#086bc5"/>
  <ellipse cx="215" cy="625" rx="58" ry="23" fill="#f8fbff"/>
  <ellipse cx="385" cy="625" rx="58" ry="23" fill="#f8fbff"/>

  <!-- Tangan -->
  <ellipse cx="145" cy="475" rx="48" ry="95" fill="url(#blue)"
           transform="rotate(15 145 475)"/>
  <ellipse cx="455" cy="475" rx="48" ry="95" fill="url(#blue)"
           transform="rotate(-15 455 475)"/>
  <circle cx="153" cy="550" r="42" fill="#f8fbff"/>
  <circle cx="447" cy="550" r="42" fill="#f8fbff"/>

  <!-- Kepala -->
  <circle cx="300" cy="270" r="205" fill="url(#blue)"/>

  <!-- Wajah putih -->
  <ellipse cx="300" cy="300" rx="155" ry="126" fill="url(#white)"/>

  <!-- Mata -->
  <ellipse cx="247" cy="240" rx="27" ry="39" fill="#fff" stroke="#222" stroke-width="4"/>
  <ellipse cx="353" cy="240" rx="27" ry="39" fill="#fff" stroke="#222" stroke-width="4"/>
  <ellipse cx="256" cy="245" rx="9" ry="13" fill="#111"/>
  <ellipse cx="344" cy="245" rx="9" ry="13" fill="#111"/>

  <!-- Hidung -->
  <circle cx="300" cy="300" r="28" fill="url(#red)" stroke="#b50000" stroke-width="3"/>
  <circle cx="291" cy="291" r="7" fill="#ffb0b0"/>

  <!-- Garis hidung -->
  <path d="M300 328 C300 350 278 360 254 364
           M300 328 C300 350 322 360 346 364"
        fill="none" stroke="#222" stroke-width="4" stroke-linecap="round"/>

  <!-- Kumis -->
  <g fill="none" stroke="#222" stroke-width="5" stroke-linecap="round">
    <path d="M185 265 L80 240"/>
    <path d="M183 300 L72 300"/>
    <path d="M188 335 L92 360"/>
    <path d="M415 265 L520 240"/>
    <path d="M417 300 L528 300"/>
    <path d="M412 335 L508 360"/>
  </g>

  <!-- Mulut -->
  <path d="M230 365 Q300 455 370 365"
        fill="none" stroke="#222" stroke-width="6" stroke-linecap="round"/>
  <path d="M248 374 Q300 405 352 374"
        fill="#ef476f" stroke="#222" stroke-width="3"/>

  <!-- Kalung -->
  <path d="M202 410 Q300 460 398 410"
        fill="none" stroke="#e60000" stroke-width="18"/>
  <circle cx="300" cy="437" r="28" fill="url(#bell)" stroke="#b66b00" stroke-width="4"/>
  <path d="M284 450 Q300 465 316 450"
        fill="none" stroke="#b66b00" stroke-width="4"/>
  <circle cx="300" cy="428" r="5" fill="#fff8b0"/>

  <!-- Kilau -->
  <ellipse cx="200" cy="145" rx="55" ry="24" fill="#fff" opacity=".3"
           transform="rotate(-25 200 145)"/>
</svg>