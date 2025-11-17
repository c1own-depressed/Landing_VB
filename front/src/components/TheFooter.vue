<template>
  <footer class="footer-wrapper">
    <div class="footer-content">
      <span>SINCE © 2016</span>
      <span class="desktop-only">VAPE BROTHERS</span>
      <span class="desktop-only">ALL RIGHTS RESERVED</span>
    </div>
  </footer>
</template>

<script setup>
</script>

<style scoped>
.footer-wrapper {
  position: fixed;
  bottom: 0;
  left: 0;
  width: 100%;
  height: 74px;
  background-color: #ffffff;
  border-top: 1px solid #e0e0e0;
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 100;
}

.footer-content {
  width: 100%;
  padding: 0 20px;
  box-sizing: border-box;
  display: flex;
  justify-content: center;
  align-items: center;
}

.desktop-only {
  display: none;
}

span {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  color: #000000;
  font-weight: 500;
  font-size: 18px;
  line-height: 26px;
  text-transform: uppercase;
}

@media (min-width: 1024px) {
  .footer-wrapper {
    height: 90px;
  }

  .footer-content {
    max-width: 100%;
    padding: 0 40px 0 40px;

    justify-content: space-between;

    position: relative;
  }

  .footer-content > .desktop-only:nth-child(2) {
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
  }

  .desktop-only {
    display: inline;
  }
}
</style>