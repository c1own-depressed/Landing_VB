<template>
  <header class="header-wrapper" :class="{ 'on-homepage': isHomePage }">
    <div class="header-content">
      <RouterLink to="/" class="header-icon non-desktop">
        <img :src="homeIcon" alt="Home" />
      </RouterLink>

      <nav class="nav-block left desktop-only">
        <RouterLink to="/shops" class="nav-link">Магазини</RouterLink>
        <RouterLink to="/blog" class="nav-link">Блог</RouterLink>
        <RouterLink to="/cashback" class="nav-link">Кешбек</RouterLink>
      </nav>

      <div class="logo-block">
        <RouterLink to="/" class="logo-link">
          <img src="@/assets/logo.png" alt="Vape Brothers Logo" class="logo-img" />
        </RouterLink>
      </div>

      <nav class="nav-block right desktop-only">
        <RouterLink to="/jobs" class="nav-link">Вакансії</RouterLink>
        <RouterLink to="/feedback" class="nav-link">Фідбек</RouterLink>
        <RouterLink to="/contacts" class="nav-link">Контакти</RouterLink>
      </nav>

      <button @click="toggleMobileNav" class="header-icon hamburger-menu non-desktop">
        <img :src="isMobileNavOpen ? closeIcon : burgerIcon" alt="Menu" />
      </button>
    </div>

    <nav class="mobile-nav" :class="{ 'is-open': isMobileNavOpen }">
      <div class="mobile-nav-header">
        <RouterLink to="/" @click="toggleMobileNav" class="header-icon">
          <img :src="homeIcon" alt="Home" />
        </RouterLink>
        <div class="logo-block">
          <RouterLink to="/" @click="toggleMobileNav">
            <img src="@/assets/logo.png" alt="Vape Brothers Logo" class="logo-img" />
          </RouterLink>
        </div>
        <button @click="toggleMobileNav" class="header-icon">
          <img :src="closeIcon" alt="Close menu" />
        </button>
      </div>

      <div class="mobile-nav-links">
        <RouterLink to="/shops" @click="toggleMobileNav">Магазини</RouterLink>
        <RouterLink to="/blog" @click="toggleMobileNav">Блог</RouterLink>
        <RouterLink to="/cashback" @click="toggleMobileNav">Кешбек</RouterLink>
        <RouterLink to="/jobs" @click="toggleMobileNav">Вакансії</RouterLink>
        <RouterLink to="/feedback" @click="toggleMobileNav">Фідбек</RouterLink>
        <RouterLink to="/contacts" @click="toggleMobileNav">Контакти</RouterLink>
      </div>

      <div class="mobile-nav-footer">
        <span>SINCE © 2016</span>
      </div>
    </nav>
  </header>
</template>

<script setup>
import { ref, computed } from 'vue';
import { useRoute, RouterLink } from 'vue-router';

import homeIcon from '@/assets/home.png';
import burgerIcon from '@/assets/burger.png';
import closeIcon from '@/assets/close.png';

const route = useRoute();
const isHomePage = computed(() => route.path === '/');

const isMobileNavOpen = ref(false);

const toggleMobileNav = () => {
  isMobileNavOpen.value = !isMobileNavOpen.value;
};
</script>

<style scoped>
.header-wrapper {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  background-color: #fff;
  height: 89px;
  padding: 20px 20px;
  box-sizing: border-box;
  display: flex;
  justify-content: space-between;
  align-items: center;
  z-index: 1001;
}

.header-content {
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.desktop-only { display: none; }
.logo-img { width: 159px; height: 49px; display: block; }

.header-icon {
  width: 36px;
  height: 36px;
  background: transparent;
  border: none;
  cursor: pointer;
  padding: 0;
  display: flex;
  justify-content: center;
  align-items: center;
}
.header-icon img { width: 36px; height: 36px; }

.mobile-nav {
  position: fixed;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100vh;
  background-color: white;
  z-index: 1002;
  transition: left 0.3s ease-in-out;
  display: flex;
  flex-direction: column;
}
.mobile-nav.is-open { left: 0; }

.mobile-nav-header {
  width: 100%;
  height: 89px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
  box-sizing: border-box;
  flex-shrink: 0;
}

.mobile-nav-links {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  margin-top: 64px;
}
.mobile-nav-links a { font-size: 24px; line-height: 27px; height: 36px; display: flex; align-items: center; }
.mobile-nav-footer { position: absolute; bottom: 0; left: 0; width: 100%; height: 74px; display: flex; justify-content: center; align-items: center; font-size: 18px; }

a { text-decoration: none; font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif; color: #000000; font-weight: 500; text-transform: uppercase; white-space: nowrap; }

@media (min-width: 768px) and (max-width: 1023px) {
  .header-wrapper {
    height: 104px;
    padding: 20px 23px;
  }
  .logo-img { width: 206px; height: 64px; }
  .header-icon { width: 46px; height: 46px; }
  .header-icon img { width: 46px; height: 46px; }

  .mobile-nav-header {
    height: 104px;
    padding: 0 23px;
  }
}

@media (min-width: 1024px) {
  .non-desktop { display: none; }
  .desktop-only { display: flex; }

  .header-wrapper {
    position: relative;
    height: auto;
    padding: 40px 0 24px 0;
    justify-content: center;
  }
  .header-content {
    width: 100%;
    height: 115px;
    padding: 0 50px 0 40px;
    align-items: flex-start;
  }
  .logo-block { width: 452px; height: 115px; display: flex; justify-content: center; align-items: center; }
  .logo-img { width: 372px; height: 115px; }
  .nav-block { gap: 40px; height: 42px; align-items: center; }

  .nav-block a {
    font-size: 18px;
    line-height: 26px;
    filter: blur(3.4px);
    transition: filter 0.3s ease, color 0.3s ease;
  }

  .on-homepage .nav-block a {
    filter: blur(0);
  }

  .nav-block a:hover,
  .nav-block a.router-link-active {
    filter: blur(0);
    color: #000;
  }
}
</style>