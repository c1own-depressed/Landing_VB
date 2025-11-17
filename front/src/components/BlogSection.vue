<template>
  <section class="blog-section">
    <header class="section-header">
      <h2 class="section-title">Блог</h2>
      <router-link to="/blog" class="view-all-link">Перейти в розділ</router-link>
    </header>
    <div class="posts-list">
      <BlogPostCard
          v-for="post in posts"
          :key="post.id"
          :id="post.id"
          :title="post.title"
          :date="post.date"
          :image="post.image"
      />
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';
import BlogPostCard from './BlogPostCard.vue';

const posts = ref([]);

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
    const response = await axios.get('http://localhost:8000/posts/?skip=0&limit=2');

    posts.value = response.data.map(post => ({
      id: post.id,
      title: post.title,
      image: getImageUrl(post.photo_path),
      date: formatDate(post.created_at)
    }));

  } catch (error) {
    console.error("Не вдалося завантажити останні пости:", error);
  }
});

</script>

<style scoped>
.blog-section {
  width: 100%;
  padding: 0 20px;
  box-sizing: border-box;
  margin-top: 44px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.section-title { margin: 0; font-size: 24px; line-height: 27px; font-weight: 500; color: #000000; text-transform: uppercase; }
.view-all-link { font-size: 20px; line-height: 36px; font-weight: 500; color: #307FE2; text-decoration: underline; text-underline-offset: 8px; }

.posts-list {
  display: flex;
  flex-direction: column;
  gap: 32px;
}

@media (min-width: 768px) and (max-width: 1023px) {
  .blog-section {
    padding: 0 24px;
    margin-top: 40px;
  }
  .section-header {
    margin-bottom: 36px;
  }

  .posts-list {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
  }
}

@media (min-width: 1024px) {
  .blog-section {
    display: none;
  }
}
</style>