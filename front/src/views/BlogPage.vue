<template>
  <div class="blog-wrapper">
    <div class="blog-container">

      <div class="blog-header">
        <h1>БЛОГ</h1>
        <router-link v-if="isAdmin" to="/admin/create-post" class="create-post-link">
          СТВОРИТИ ПУБЛІКАЦІЮ
        </router-link>
      </div>

      <div class="posts-grid desktop-grid">
        <BlogPostCard
            v-for="post in paginatedPosts"
            :key="post.id"
            :id="post.id"
            :image="post.image"
            :title="post.title"
            :date="post.date"
        />
      </div>

      <div class="posts-grid mobile-grid">
        <BlogPostCard
            v-for="post in allPosts"
            :key="post.id"
            :id="post.id"
            :image="post.image"
            :title="post.title"
            :date="post.date"
        />
      </div>

      <nav class="pagination">
        <button @click="prevPage" class="pagination-arrow" :disabled="currentPage === 1">
          <span>&lt;</span>
        </button>
        <ul class="pagination-numbers">
          <li v-for="page in totalPages" :key="page">
            <button @click="goToPage(page)" :class="{ 'active': page === currentPage }">
              {{ page }}
            </button>
          </li>
        </ul>
        <button @click="nextPage" class="pagination-arrow" :disabled="currentPage === totalPages">
          <span>&gt;</span>
        </button>
      </nav>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import axios from 'axios';
import BlogPostCard from '@/components/BlogPostCard.vue';

const currentPage = ref(1);
const postsPerPage = 6;
const allPosts = ref([]);
const isAdmin = ref(false);

const formatDate = (dateString) => {
  const date = new Date(dateString);
  const day = String(date.getDate()).padStart(2, '0');
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const year = date.getFullYear();
  return `${day}.${month}.${year}`;
};

const getImageUrl = (path) => {
  return `http://localhost:8000/${path}`;
};

onMounted(async () => {
  try {
    const response = await axios.get('http://localhost:8000/posts/');
    allPosts.value = response.data.map(post => ({
      id: post.id,
      title: post.title,
      image: getImageUrl(post.photo_path),
      date: formatDate(post.created_at)
    }));
  } catch (error) {
    console.error("Не вдалося завантажити пости:", error);
  }

  const token = localStorage.getItem('accessToken');
  if (token) {
    try {
      await axios.get('http://localhost:8000/check-admin', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      isAdmin.value = true;
    } catch (error) {
      console.log('Токен невалідний або користувач не адмін.');
      isAdmin.value = false;
    }
  }
});

const paginatedPosts = computed(() => {
  const startIndex = (currentPage.value - 1) * postsPerPage;
  const endIndex = startIndex + postsPerPage;
  return allPosts.value.slice(startIndex, endIndex);
});

const totalPages = computed(() => Math.ceil(allPosts.value.length / postsPerPage));
const goToPage = (pageNumber) => { currentPage.value = pageNumber; };
const prevPage = () => { if (currentPage.value > 1) currentPage.value--; };
const nextPage = () => { if (currentPage.value < totalPages.value) currentPage.value++; };
</script>

<style scoped>
@font-face {
  font-family: 'HelveticaNeue LT CYR 67 MedCn';
  src: url('@/assets/fonts/font.woff2') format('woff2'),
  url('@/assets/fonts/font.woff') format('woff');
  font-weight: normal;
  font-style: normal;
}
.blog-wrapper { font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif; padding: 0 40px; background-color: #fff; color: #000000; }
.blog-container { max-width: 1440px; margin: 0 auto; padding-top: 64px; padding-bottom: 120px; }

.blog-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 56px;
}

h1 {
  font-weight: 500;
  font-size: 32px;
  line-height: 42px;
  text-transform: uppercase;
  margin: 0;
}

.create-post-link {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  font-weight: 500;
  font-size: 20px;
  line-height: 36px;
  color: #307FE2;
  text-decoration: underline;
  text-transform: uppercase;
  flex-shrink: 0;
  margin-left: 20px;
}

.posts-grid { display: grid; gap: 24px; }
.desktop-grid { grid-template-columns: repeat(3, 1fr); }
.mobile-grid { display: none; }

.pagination { display: flex; justify-content: center; align-items: center; gap: 12px; margin-top: 56px; }
.pagination-arrow { font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif; font-size: 20px; line-height: 36px; color: #000000; background: none; border: none; padding: 0 20px; cursor: pointer; transition: color 0.3s ease; }
.pagination-arrow span { display: inline-block; transform: scaleY(1.5); }
.pagination-arrow:disabled { color: #888888; cursor: not-allowed; }
.pagination-numbers { display: flex; list-style: none; padding: 0; margin: 0; gap: 16px; }
.pagination-numbers button { font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif; font-weight: 500; font-size: 20px; line-height: 36px; color: #888888; background: none; border: none; padding: 0 4px; cursor: pointer; }
.pagination-numbers button.active { color: #000000; font-weight: bold; }

@media (max-width: 1024px) {
  .blog-wrapper { padding: 0 24px; }
  .blog-container { padding-top: 128px; padding-bottom: 80px; }

  .blog-header { margin-bottom: 40px; }
  h1 { /* margin-bottom: 40px; (Видалено, бо тепер на .blog-header) */ }

  .desktop-grid { display: none; }
  .mobile-grid { display: grid; grid-template-columns: repeat(2, 1fr); }
  .pagination { display: none; }
}

@media (max-width: 768px) {
  .blog-wrapper { padding: 0 20px; }
  .blog-container { padding-top: 125px; }

  .blog-header { margin-bottom: 28px; }
  h1 {
    font-size: 24px;
    line-height: 27px;
  }


  .mobile-grid { grid-template-columns: 1fr; gap: 28px; }
}
</style>