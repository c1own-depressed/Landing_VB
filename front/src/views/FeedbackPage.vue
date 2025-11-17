<template>
  <div class="feedback-wrapper">
    <div class="feedback-container">
      <div class="left-column">
        <h1>ФІДБЕК</h1>
        <a
            href="https://docs.google.com/forms/d/e/1FAIpQLSfR6DVodxOO4fS4JxE-b5jWUCXCH9CBoa2YHCVlS8UgVABjVg/viewform"
            target="_blank"
            rel="noopener noreferrer"
            class="survey-link"
        >
          Пройти опитування
        </a>
      </div>
      <div class="right-column">
        <p>Ми цінуємо твою думку, та віримо, що атмосфера — це не лише музика і світло. Це — люди.</p>
        <p>Розкажи, як пройшов твій останній досвід відвідування нашого магазину – що подобається, а що можна покращити — ми почуємо кожного. Твій відгук допомагає зробити Vape Brothers ще ближчими і справжніми!</p>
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

.feedback-wrapper {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  padding: 0 40px;
  background-color: #fff;
  color: #000000;
  transition: padding 0.3s ease;
}

.feedback-container {
  display: flex;
  gap: 168px;
  max-width: 1440px;
  margin: 0 auto;
  padding-top: 64px;
  transition: gap 0.3s ease, padding 0.3s ease;
}

.left-column {
  width: 326px;
  flex-shrink: 0;
  display: flex;
  flex-direction: column;
}

h1 {
  font-weight: 500;
  font-size: 32px;
  line-height: 42px;
  text-transform: uppercase;
  margin: 0;
  margin-bottom: 215px;
  transition: font-size 0.3s ease, margin 0.3s ease, line-height 0.3s ease;
}

.survey-link {
  font-weight: 500;
  font-size: 20px;
  line-height: 36px;
  color: #3D7FE2;
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 9px;
  transition: opacity 0.3s ease;
}

.survey-link:hover {
  opacity: 0.8;
}


.right-column {
  max-width: 866px;
  padding-top: 36px;
}

.right-column p {
  font-weight: 500;
  font-size: 18px;
  line-height: 24px;
  margin: 0;
  transition: font-size 0.3s ease;
}

.right-column p:first-child {
  margin-bottom: 24px;
}


@media (max-width: 1024px) {
  .feedback-wrapper {
    padding: 0 24px;
  }

  .feedback-container {
    flex-direction: column;
    gap: 36px;
    padding-top: 152px;
  }

  .left-column,
  .right-column {
    width: 100%;
    max-width: none;
    padding-top: 0;
  }

  .right-column {
    max-width: 582px;
    margin: 0 auto;
  }

  .left-column {
    align-items: flex-start;
    text-align: left;
    gap: 36px;
  }

  h1 {
    margin-bottom: 0;
  }
}


@media (max-width: 768px) {
  .feedback-wrapper {
    padding: 0 20px;
  }

  .feedback-container {
    gap: 36px;
    padding-top: 125px;
  }

  .left-column {
    align-items: flex-start;
    text-align: left;
    gap: 28px;
  }

  .right-column {
    margin: 0;
  }

  h1 {
    font-size: 24px;
    line-height: 27px;
  }

  .right-column p {
    font-size: 16px;
    line-height: 24px;
  }
}
</style>