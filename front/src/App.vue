<template>
  <div id="app-wrapper">
    <TheHeader />
    <main>
      <RouterView /> </main>
    <TheFooter />
  </div>
</template>

<script setup>
import TheHeader from '@/components/TheHeader.vue';
import TheFooter from '@/components/TheFooter.vue';
</script>

<style>

@font-face {
  font-family: 'HelveticaNeue LT CYR 67 MedCn';
  src: url('@/assets/fonts/font.woff2') format('woff2'),
  url('@/assets/fonts/font.woff') format('woff');
  font-weight: normal;
  font-style: normal;
}


html, body {
  margin: 0;
  padding: 0;
  width: 100%;
  height: 100vh;
  overflow: hidden;
}

body {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  background-color: #fff;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

#app-wrapper {
  height: 100vh;
  display: flex;
  flex-direction: column;

  overflow-x: hidden;
  overflow-y: auto;
}

main {
  flex-grow: 1;
  padding-bottom: 90px;
}


#app-wrapper::-webkit-scrollbar { width: 8px; }
#app-wrapper::-webkit-scrollbar-track { background: transparent; }
#app-wrapper::-webkit-scrollbar-thumb {
  background-color: rgba(0, 0, 0, 0.4);
  border-radius: 4px;
}
#app-wrapper::-webkit-scrollbar-thumb:hover { background-color: rgba(0, 0, 0, 0.6); }

#app-wrapper {
  scrollbar-width: thin;
  scrollbar-color: rgba(0, 0, 0, 0.4) transparent;
}
</style>