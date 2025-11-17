<template>
  <div class="contacts-wrapper">
    <div class="contacts-container">
      <div class="left-column">
        <h1>ЗВОРОТНІЙ ЗВ'ЯЗОК</h1>
      </div>
      <div class="right-column">
        <div class="contact-card">
          <p class="manager-name">Vape Brothers Manager</p>
          <a href="tel:+380636309181" class="phone-number">+380 63 630 91 81</a>
          <a href="https://t.me/VapeBrothersManager" target="_blank" rel="noopener noreferrer" class="telegram-link">
            Telegram
          </a>
        </div>
      </div>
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

.contacts-wrapper {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  padding: 0 40px;
  background-color: #fff;
  color: #000000;
  transition: padding 0.3s ease;
}

.contacts-container {
  display: flex;
  gap: 243px;
  max-width: 1440px;
  width: 100%;
  margin: 0 auto;
  padding-top: 64px;
  padding-bottom: 120px;
  transition: padding 0.3s ease, gap 0.3s ease, flex-direction 0.3s ease;
}

.left-column {
  width: 263px;
  flex-shrink: 0;
}

h1 {
  font-weight: 500;
  font-size: 32px;
  line-height: 42px;
  text-transform: uppercase;
  margin: 0;
  transition: font-size 0.3s ease, line-height 0.3s ease;
}

.right-column {
  display: flex;
  padding-top: 192px;
  transition: padding 0.3s ease, align-self 0.3s ease;
}

.contact-card {
  display: flex;
  flex-direction: column;
  gap: 20px;
  text-align: center;
  transition: gap 0.3s ease;
}

.manager-name {
  font-weight: 500;
  font-size: 36px;
  line-height: 47px;
  margin: 0;
  transition: font-size 0.3s ease, line-height 0.3s ease;
}

.phone-number {
  font-weight: 500;
  font-size: 18px;
  line-height: 24px;
  color: #000000;
  text-decoration: none;
  transition: opacity 0.3s ease;
}

.phone-number:hover {
  opacity: 0.7;
}

.telegram-link {
  font-weight: 500;
  font-size: 20px;
  line-height: 36px;
  color: #3D7FE2;
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 9px;
  transition: opacity 0.3s ease;
}

.telegram-link:hover {
  opacity: 0.8;
}

@media (max-width: 1024px) {
  .contacts-wrapper {
    padding: 0 24px;
  }

  .contacts-container {
    flex-direction: column;
    align-items: flex-start;
    gap: 248px;
    padding-top: 152px;
    padding-bottom: 100px;
  }

  .left-column {
    width: auto;
  }

  .right-column {
    padding-top: 0;
    align-self: center;
  }
}

@media (max-width: 768px) {
  .contacts-wrapper {
    padding: 0 20px;
  }

  .contacts-container {
    gap: 183px;
    padding-top: 125px;
    padding-bottom: 80px;
  }

  .right-column {
    align-self: center;
  }

  h1 {
    font-size: 24px;
    line-height: 27px;
  }

  .contact-card {
    gap: 16px;
    text-align: center;
  }

  .manager-name {
    font-size: 24px;
    line-height: 27px;
  }
}
</style>