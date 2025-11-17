<template>
  <div class="jobs-wrapper">
    <div class="jobs-container">
      <div class="left-column">
        <h1>ДОЄДНУЙСЯ У КОМАНДУ VAPE BROTHERS</h1>
        <div class="cta-links">
          <a href="https://forms.gle/6pJxLZz3K3KQMYsj7" target="_blank" rel="noopener noreferrer">Заповнюй форму</a>
          <router-link to="/contacts">Телефонуй</router-link>
          <a href="https://t.me/vapebrothersrecruiter" target="_blank" rel="noopener noreferrer">Telegram</a>
        </div>
      </div>

      <div class="right-column">
        <p>Ми створюємо простір, де вейпінг — це не просто звичка, а культура вибору, смаку та стилю життя. Vape Brothers — для тих, хто цінує свободу, шукає якість і хоче бути собою в кожній деталі — від смаку до стилю.</p>

        <p class="sub-heading">НАШІ ЦІННОСТІ</p>
        <ol>
          <li>Якість без компромісів — лише оригінальні продукти перевірених світових брендів.</li>
          <li>Чесність і відкритість — ми не нав’язуємо, а допомагаємо обрати те, що справді підходить.</li>
          <li>Свобода вираження — кожен може знайти свій стиль, свій смак і свій ритм.</li>
          <li>Ком’юніті — ми не просто мережа магазинів, ми спільнота однодумців, які поважають вибір інших.</li>
        </ol>

        <div class="final-text-block">
          <p>Ми - це команда людей, які кайфують від того, що роблять, і щодня доводять: стиль, сервіс і чесність можуть іти поруч.</p>
          <p>Ми не шукаємо ідеальних — ми шукаємо своїх.<br>Тих, хто любить спілкування, відчуває ритм й вміє створювати атмосферу “як для себе”.</p>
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


.jobs-wrapper {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  padding: 0 40px;
  background-color: #fff;
  color: #000000;
  transition: padding 0.3s ease;
}

.jobs-container {
  display: flex;
  gap: 13%;
  max-width: 1440px;
  margin: 0 auto;
  padding-bottom: 80px;
}

.left-column {
  display: flex;
  flex-direction: column;
  width: 326px;
  padding-top: 64px;
  flex-shrink: 0;
}

h1 {
  font-weight: 500;
  font-size: 32px;
  line-height: 42px;
  text-transform: uppercase;
  margin: 0;
  transition: font-size 0.3s ease;
}

.cta-links {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-top: 180px;
  transition: margin 0.3s ease, flex-direction 0.3s ease;
}

.cta-links a,
.cta-links .router-link-active,
.cta-links .router-link-exact-active {
  font-weight: 500;
  font-size: 20px;
  line-height: 36px;
  color: #3D7FE2;
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 9px;
  transition: opacity 0.3s ease;
}

.cta-links a:hover {
  opacity: 0.8;
}


.right-column {
  padding-top: 135px;
  max-width: 784px;
}

.right-column p,
li {
  font-weight: normal;
  font-size: 18px;
  line-height: 24px;
  transition: font-size 0.3s ease;
}

.right-column p {
  margin: 0 0 24px 0;
}

.sub-heading {
  margin-top: 32px;
  margin-bottom: 16px;
  text-transform: uppercase;
}

ol {
  list-style-position: inside;
  padding-left: 0;
  margin: 0 0 32px 0;
}

li::marker {
  font-weight: 500;
}

li:last-child {
  margin-bottom: 0;
}

.final-text-block p {
  margin-bottom: 0;
}

@media (max-width: 1024px) {
  .jobs-wrapper {
    padding: 40px 24px;
  }

  .jobs-container {
    padding-top: 90px;
    padding-bottom: 40px;
    flex-direction: column;
    gap: 40px;
  }

  .left-column {
    width: 100%;
    max-width: none;
    padding-top: 0;
    gap: 20px;
  }

  .right-column {
    width: 100%;
    max-width: 701px;
    padding-top: 0;
    margin: 0 auto;
  }

  .cta-links {
    margin-top: 0;
    flex-direction: row;
    gap: 20px;
  }
}

@media (max-width: 768px) {
  .jobs-wrapper {
    padding: 24px 20px;
  }

  .jobs-container {
    padding-top: 88px;
    gap: 32px;
  }

  h1 {
    font-size: 24px;
    line-height: 27px;
  }

  .cta-links {
    gap: 10px;
    flex-wrap: wrap;
  }

  .right-column p,
  li {
    font-size: 16px;
  }
}
</style>