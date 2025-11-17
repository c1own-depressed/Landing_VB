<template>
  <div class="mobile-nav-overlay">
    <header class="mobile-header">
      <button @click="closeNav" class="icon-button">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><polyline points="9 22 9 12 15 12 15 22"></polyline></svg>
      </button>
      <img src="@/assets/logo.png" alt="Vape Brothers Logo" class="logo-image" />
      <button @click="closeNav" class="icon-button close-button">
        <svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
      </button>
    </header>

    <nav class="main-nav">
      <ul>
        <li><a href="#">МАГАЗИНИ</a></li>
        <li><a href="#">БЛОГ</a></li>
        <li><a href="#">КЕШБЕК</a></li>
        <li><a href="#">ВАКАНСІЇ</a></li>
        <li><a href="#">ФІДБЕК</a></li>
        <li><a href="#">КОНТАКТИ</a></li>
      </ul>
    </nav>

    <footer class="mobile-footer">
      <span>SINCE © 2016</span>
    </footer>
  </div>
</template>

<script>
export default {
  name: 'MobileNav',
  methods: {
    closeNav() {
      this.$emit('close');
    }
  }
}
</script>

<style scoped>
.mobile-nav-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: #fff;
  z-index: 1000;
  display: flex;
  flex-direction: column;
}

.mobile-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  flex-shrink: 0;
}

.logo-image {
  height: 30px;
}

.icon-button {
  background: none;
  border: none;
  cursor: pointer;
  padding: 5px;
  color: #000;
}

.main-nav {
  flex-grow: 1;
  display: flex;
  justify-content: center;
  align-items: center;
}

.main-nav ul {
  list-style: none;
  padding: 0;
  text-align: center;
}

.main-nav li {
  margin: 30px 0;
}

.main-nav a {
  color: #000;
  text-decoration: none;
  font-size: 24px;
  font-weight: 500;
  text-transform: uppercase;
}

.mobile-footer {
  padding: 30px;
  text-align: center;
  color: #000;
  font-weight: 500;
  background: linear-gradient(to top, rgba(0,0,0,0.05), transparent);
  flex-shrink: 0;
}
</style>