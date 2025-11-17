<template>
  <section class="hero-wrapper">
    <div class="hero-slide">
      <div
          class="slide-background"
          :style="{ backgroundImage: `url(${currentSlide.image})` }"
          :key="currentSlideIndex"
      ></div>
      <div class="noise-overlay"></div>
      <div class="gradient-overlay"></div>

      <div class="hero-content">
        <h1>{{ correctedTitle }}</h1>
        <router-link :to="currentSlide.buttonLink" class="cta-button">
          {{ currentSlide.buttonText }}
        </router-link>
      </div>

      <button @click="manualPrevSlide" class="slider-arrow left">
        <img :src="leftArrow" alt="Previous slide" class="arrow-img" />
      </button>
      <button @click="manualNextSlide" class="slider-arrow right">
        <img :src="rightArrow" alt="Next slide" class="arrow-img" />
      </button>

      <div class="slider-dots">
        <span
            v-for="(slide, index) in slides"
            :key="index"
            class="dot"
            :class="{ active: index === currentSlideIndex }"
            @click="goToSlide(index)"
        ></span>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue';
import bannerImage1 from '@/assets/banner-image.jpg';
import bannerImage2 from '@/assets/banner-image2.png';
import leftArrow from '@/assets/left.png';
import rightArrow from '@/assets/right.png';

const slides = ref([
  {
    title: 'ВІДПРАВЛЯЙ СВОЇ БОНУСИ З КЕШБЕКУ НА ПОТРЕБИ АРМІЇ',
    image: bannerImage1,
    buttonText: 'Як працює система кешбеку?',
    buttonLink: '/cashback'
  },
  {
    title: 'ПОДІЛИСЬ СВОЇМ ВРАЖЕННЯМ ПРО VAPE BROTHERS',
    image: bannerImage2,
    buttonText: 'Чекаємо на твій відгук',
    buttonLink: '/feedback'
  }
]);

const currentSlideIndex = ref(0);
let slideInterval = null;
const isThrottled = ref(false);
const currentSlide = computed(() => slides.value[currentSlideIndex.value]);


const correctedTitle = computed(() => {
  if (!currentSlide.value) return '';
  const originalTitle = currentSlide.value.title;
  return originalTitle.toUpperCase().replace(/Ї/g, '\u00CF');
});

const changeSlide = (direction) => {
  if (direction === 'next') {
    currentSlideIndex.value = (currentSlideIndex.value + 1) % slides.value.length;
  } else if (direction === 'prev') {
    currentSlideIndex.value = (currentSlideIndex.value - 1 + slides.value.length) % slides.value.length;
  }
};

const startTimer = () => {
  clearInterval(slideInterval);
  slideInterval = setInterval(() => changeSlide('next'), 4000);
};

const manualNextSlide = () => {
  changeSlide('next');
  startTimer();
};

const manualPrevSlide = () => {
  changeSlide('prev');
  startTimer();
};

const goToSlide = (index) => {
  currentSlideIndex.value = index;
  startTimer();
};

const handleScroll = (event) => {
  if (isThrottled.value) return;
  isThrottled.value = true;
  if (event.deltaY > 0) {
    manualNextSlide();
  } else if (event.deltaY < 0) {
    manualPrevSlide();
  }
  setTimeout(() => {
    isThrottled.value = false;
  }, 800);
};

onMounted(() => {
  startTimer();
  if (window.innerWidth >= 1024) {
    window.addEventListener('wheel', handleScroll);
  }
});

onUnmounted(() => {
  clearInterval(slideInterval);
  if (window.innerWidth >= 1024) {
    window.removeEventListener('wheel', handleScroll);
  }
});
</script>

<style scoped>
.hero-wrapper {
  width: 100%;
  padding: 0;
  box-sizing: border-box;
  margin-top: 89px;
}
.hero-slide {
  position: relative;
  width: 100%;
  height: 451px;
  border-radius: 0 0 12px 12px;
  overflow: hidden;
  color: white;
}
.slide-background {
  position: absolute;
  width: 100%;
  height: 100%;
  z-index: 1;
  background-size: cover;
  background-position: 59% center;
  animation: fadeIn 0.8s ease-in-out;
}
@keyframes fadeIn { from { opacity: 0.4; } to { opacity: 1; } }

.noise-overlay, .gradient-overlay {
  position: absolute;
  width: 100%;
  height: 100%;
  top: 0;
  left: 0;
  pointer-events: none;
}

.hero-content {
  position: absolute;
  top: 120px;
  left: 20px;
  width: 199px;
  z-index: 4;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  text-align: left;
  gap: 28px;
}
h1 {
  margin: 0;
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  font-weight: 500;
  color: #FFFFFF;
  font-size: 32px;
  line-height: 42px;
  text-transform: uppercase;
}

.cta-button {
  width: 240px;
  color: #fff;
  font-size: 18px;
  line-height: 26px;
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 6px;
  transition: opacity 0.3s;
  font-family: 'HelveticaNeue LT CYR 55 Roman', sans-serif;
  font-weight: 400;
}

.slider-arrow {
  position: absolute;
  top: 383px;
  width: 28px;
  height: 40px;
  background: transparent;
  border: none;
  cursor: pointer;
  z-index: 5;
  display: flex;
  justify-content: center;
  align-items: center;
  opacity: 0.7;
  transition: opacity 0.3s;
}
.slider-arrow.left { left: 20px; }
.slider-arrow.right { right: 20px; }
.arrow-img { width: 16px; height: 32px; }

.slider-dots {
  position: absolute;
  bottom: 20px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 5;
  display: flex;
  gap: 12px;
}
.dot {
  width: 8px;
  height: 8px;
  background-color: rgba(255, 255, 255, 0.5);
  border-radius: 50%;
  cursor: pointer;
  transition: background-color 0.3s;
}
.dot.active { background-color: white; }

@media (min-width: 768px) and (max-width: 1023px) {
  .hero-wrapper { margin-top: 127px; padding: 0 24px; }
  .hero-slide { height: 374px; border-radius: 16px; }
  .hero-content { top: 88px; left: 93px; width: 352px; gap: 20px; }
  h1 { font-size: 36px; line-height: 47px; }
  .cta-button {
    width: fit-content;
    font-size: 24px;
    line-height: 36px;
    padding: 11px 0;
    text-decoration-thickness: 2px;
    text-underline-offset: 8px;
  }
  .slider-arrow { top: 50%; transform: translateY(-50%); width: 62px; height: 62px; }
  .slider-arrow.left { left: 0px; }
  .slider-arrow.right { right: 0px; }
  .arrow-img { width: 16px; height: 32px; }
  .dot { width: 10px; height: 10px; }
}

@media (min-width: 1024px) {
  .slide-background { background-position: center; }
  .hero-wrapper { margin-top: 64px; padding: 0 40px; margin-bottom: 30px; }
  .hero-slide { height: 519px; border-radius: 16px; }
  .hero-content { top: 120px; left: 115px; width: 543px; gap: 40px; }
  h1 { font-size: 64px; line-height: 70px; }
  .cta-button {
    width: fit-content;
    font-size: 24px;
    line-height: 36px;
    text-decoration-thickness: 2px;
    text-underline-offset: 8px;
    padding: 0;
  }
  .slider-arrow { top: 50%; transform: translateY(-50%); width: 62px; height: 62px; }
  .slider-arrow.left { left: 30px; }
  .slider-arrow.right { right: 30px; }
  .arrow-img { width: 16px; height: 32px; }
  .dot { width: 10px; height: 10px; }
}
</style>