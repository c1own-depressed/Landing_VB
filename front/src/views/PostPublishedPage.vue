<template>
  <div class="post-published-wrapper">
    <div class="post-published-container">
      <h1>ПУБЛІКАЦІЯ УСПІШНО СТВОРЕНА</h1>
      <router-link to="/blog" class="nav-link">
        ПЕРЕЙТИ ДО ПУБЛІКАЦІЇ
      </router-link>
    </div>
  </div>
</template>

<script setup>
</script>

<style scoped>
@font-face {
  font-family: 'HelveticaNeue LT CYR 67 MedCn';
  src: url('@/assets/fonts/font.woff2') format('woff2'),
  url('@/assets/fonts/font.woff') format('woff');
  font-weight: normal;
  font-style: normal;
}

.post-published-wrapper {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  padding: 0px 40px 80px 40px;
  background-color: #fff;
  color: #000;

  min-height: calc(100vh - 89px - 80px);
  display: flex;
  justify-content: center;
  align-items: center;
}

.post-published-container {
  width: 471px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
}

h1 {
  font-weight: 500;
  font-size: 36px;
  line-height: 47px;
  text-transform: uppercase;
  color: #000000;
  text-align: center;
  margin: 0;
}

.nav-link {
  font-weight: 500;
  font-size: 20px;
  line-height: 36px;
  color: #307FE2;
  text-decoration: underline;
  text-transform: uppercase;
}


@media (max-width: 767.98px) {
  .post-published-wrapper {
    padding: 36px 20px 80px 20px;
    align-items: center;
    justify-content: center;
    min-height: calc(100vh - 89px - 80px - 36px - 80px);
  }

  .post-published-container {
    width: 335px;
    gap: 12px;
  }

  h1 {
    font-size: 24px;
    line-height: 27px;
  }

  .nav-link {
    font-size: 20px;
    line-height: 36px;
  }
}
</style>