<template>
  <div class="cashback-wrapper">
    <div class="cashback-container">
      <div class="left-column">
        <h1>ЯК ПРАЦЮЄ СИСТЕМА КЕШБЕКУ У VAPE BROTHERS</h1>
        <a href="https://telegra.ph/Garant%D1%96ya-07-04" target="_blank" rel="noopener noreferrer" class="warranty-link">
          Інформація про гарантію
        </a>
      </div>
      <div class="right-column">
        <p>Ми цінуємо своїх постійних клієнтів і завжди віддячуємо за вибір.</p>
        <ul>
          <li>Отримуй бонуси з кожної покупки — і витрачай їх, коли захочеш.</li>
          <li>Бали не згорають, діють без обмежень і завжди з тобою.</li>
          <li>Твій кешбек — твоя свобода вибору.</li>
        </ul>
        <div class="special-offer-block">
          <p>Особлива пропозиція для захисників.</p>
          <p>Ми поважаємо тих, хто захищає Україну, тож підготували особливий бонус.</p>
          <p>Чекаємо саме на тебе</p>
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

.cashback-wrapper {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  padding: 0 40px;
  background-color: #fff;
  color: #000000;
  transition: padding 0.3s ease;
}

.cashback-container {
  display: flex;
  gap: 96px;
  max-width: 1440px;
  margin: 0 auto;
}

.left-column {
  display: flex;
  flex-direction: column;
  width: 398px;
  padding-top: 64px;
}

h1 {
  font-weight: 500;
  font-size: 32px;
  line-height: 42px;
  text-transform: uppercase;
  margin: 0;
  transition: font-size 0.3s ease;
}

.warranty-link {
  display: inline-block;
  font-weight: 500;
  font-size: 20px;
  line-height: 36px;
  color: #3D7FE2;
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 9px;
  transition: opacity 0.3s ease, margin 0.3s ease;
  margin-top: 238px;
}

.warranty-link:hover {
  opacity: 0.8;
}


.right-column {
  max-width: 581px;
  padding-top: 135px;
}

.right-column p,
li {
  font-weight: 500;
  font-size: 18px;
  line-height: 24px;
  transition: font-size 0.3s ease;
}

.right-column p {
  margin: 0 0 24px 0;
}

ul {
  list-style-type: '•  ';
  padding-left: 30px;
}

li {
  padding-left: 8px;
  margin-bottom: 8px;
}

li:last-child {
  margin-bottom: 24px;
}

.special-offer-block p {
  margin-bottom: 0;
}
.special-offer-block p:last-child {
  margin-top: 26px;
}


@media (max-width: 1024px) {
  .cashback-wrapper {
    padding: 40px 24px;
  }

  .cashback-container {
    flex-direction: column;
    gap: 40px;
  }

  .left-column{
    width: 382px;
  }
  .right-column {
    width: 100%;
    max-width: none;
    padding-top: 0;
  }

  .left-column {
    gap: 34px;
  }

  .right-column {
    margin: 0 auto;
    max-width: 581px;
  }

  .warranty-link {
    margin-top: 0;
  }

  .right-column p,
  li {
    font-size: 16px;
  }
}


@media (max-width: 768px) {
  .cashback-wrapper {
    padding: 30px 20px 24px;
  }

  .left-column {
    gap: 20px;
    width: 100%;
  }

  h1 {
    font-size: 24px;
    line-height: 27px;
  }

  li:last-child {
    margin-bottom: 20px;
  }

  .special-offer-block p:last-child {
    margin-top: 20px;
  }
}
</style>