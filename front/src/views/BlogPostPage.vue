<template>
  <div class="post-page-wrapper">
    <div class="post-container" v-if="post.id">
      <h1 class="post-title">{{ post.title }}</h1>
      <header class="post-header">
        <router-link to="/blog" class="back-link">БЛОГ</router-link>
        <span class="post-date">{{ post.date }}</span>
      </header>
      <img :src="post.image" :alt="post.title" class="post-image" />
      <div class="post-content" v-html="post.content"></div>

      <div v-if="isAdmin" class="admin-actions">
        <router-link :to="`/admin/edit-post/${post.id}`" class="admin-link">
          РЕДАГУВАТИ
        </router-link>
        <button @click="showDeleteModal = true" class="admin-link delete-button">
          ВИДАЛИТИ
        </button>
      </div>
    </div>

    <Teleport to="body">
      <DeleteConfirmation
          v-if="showDeleteModal"
          @cancel="showDeleteModal = false"
          @confirm="handleDelete"
      />
    </Teleport>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import axios from 'axios';
import DeleteConfirmation from '@/components/DeleteConfirmation.vue';

const router = useRouter();
const route = useRoute();
const isAdmin = ref(false);
const post = ref({});
const showDeleteModal = ref(false);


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

  const postId = route.params.id;
  if (!postId) {
    console.error("ID поста не знайдено");
    router.push('/blog');
    return;
  }

  try {
    const response = await axios.get(`http://localhost:8000/posts/${postId}`);
    const rawPost = response.data;
    post.value = {
      id: rawPost.id,
      title: rawPost.title,
      content: rawPost.text,
      image: getImageUrl(rawPost.photo_path),
      date: formatDate(rawPost.created_at)
    };
  } catch (error) {
    console.error("Не вдалося завантажити пост:", error);
    router.push('/blog');
  }
});


const handleDelete = async () => {
  showDeleteModal.value = false;

  try {
    const token = localStorage.getItem('accessToken');
    if (!token) {
      alert('Будь ласка, увійдіть знову.');
      router.push('/apanel');
      return;
    }

    await axios.delete(`http://localhost:8000/posts/${post.value.id}`, {
      headers: { 'Authorization': `Bearer ${token}` }
    });

    router.push('/admin/post-deleted');

  } catch (error) {
    console.error('Помилка видалення:', error);
    if (error.response && error.response.status === 401) {
      alert('Сесія застаріла. Будь ласка, увійдіть знову.');
      router.push('/apanel');
    } else {
      alert('Не вдалося видалити публікацію.');
    }
  }
};
</script>

<style scoped>
@font-face {
  font-family: 'HelveticaNeue LT CYR 67 MedCn';
  src: url('@/assets/fonts/font.woff2') format('woff2'),
  url('@/assets/fonts/font.woff') format('woff');
  font-weight: normal;
  font-style: normal;
}
.post-page-wrapper {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  padding: 0 40px;
  background-color: #fff;
  color: #000000;
}
.post-container {
  max-width: 1440px;
  margin: 0 auto;
  padding-top: 64px;
  padding-bottom: 120px;
  display: grid;
  grid-template-columns: 1.15fr 1fr;
  grid-template-rows: auto auto 1fr auto;
  gap: 0 8%;
  position: relative;
}

.post-header { grid-column: 1 / 2; grid-row: 1 / 2; }
.post-image { grid-column: 1 / 2; grid-row: 2 / 4; }
.post-title { grid-column: 2 / 3; grid-row: 2 / 3; align-self: start; }
.post-content { grid-column: 2 / 3; grid-row: 3 / 4; }

.admin-actions {
  grid-column: 2 / 3;
  grid-row: 4 / 5;
  display: flex;
  justify-content: flex-end;
  gap: 24px;
  margin-top: 32px;
}

.admin-link {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  font-weight: 500;
  font-size: 20px;
  line-height: 36px;
  color: #307FE2;
  text-decoration: underline;
  text-transform: uppercase;
}
.delete-button {
  background: none;
  border: none;
  cursor: pointer;
  padding: 0;
  color: #307FE2;
}
.delete-button:hover {
  opacity: 0.8;
}


.post-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 56px;
}
.back-link { font-weight: 500; font-size: 32px; line-height: 42px; color: #888888; text-decoration: none; text-transform: uppercase; transition: opacity 0.3s ease; }
.back-link:hover { opacity: 0.7; }

.post-date {
  position: absolute;
  top: 82px;
  right: 0;
  font-weight: 500;
  font-size: 18px;
  line-height: 24px;
  color: #888888;
}

.post-title { font-weight: 500; font-size: 32px; line-height: 42px; text-transform: uppercase; margin: 0; margin-bottom: 24px; }
.post-image { width: 100%; height: auto; aspect-ratio: 668 / 415; border-radius: 12px; object-fit: cover; }
.post-content { font-weight: 500; font-size: 18px; line-height: 24px; }
.post-content :deep(p) {
  margin: 0 0 1em 0;
}
.post-content :deep(p:last-child) {
  margin-bottom: 0;
}
.post-content :deep(ul), .post-content :deep(ol) {
  padding-left: 24px;
  margin: 1em 0;
}
.post-content :deep(blockquote) {
  border-left: 3px solid #ccc;
  padding-left: 12px;
  margin: 1em 0;
  font-style: italic;
}

@media (max-width: 1024px) {
  .post-page-wrapper { padding: 0 24px; }
  .post-container {
    display: flex;
    flex-direction: column;
    padding-top: 128px;
    padding-bottom: 80px;
    gap: 0;
    position: static;
  }
  .post-header { order: 1; margin-bottom: 24px; display: flex; justify-content: space-between; align-items: flex-end; }
  .post-date { position: static; }
  .post-image { order: 2; height: auto; aspect-ratio: 1.6 / 1; margin-bottom: 32px; }
  .post-title { order: 3; margin-bottom: 24px; }
  .post-content { order: 4; }
  .admin-actions {
    order: 5;
    justify-content: flex-end;
    margin-top: 32px;
  }
}

@media (max-width: 768px) {
  .post-page-wrapper { padding: 0 20px; }
  .post-container { padding-top: 125px; }
  .back-link { font-size: 24px; line-height: 27px; }
  .post-date { font-size: 16px; line-height: 20px; }
  .post-title { font-size: 24px; line-height: 27px; }
  .post-content { font-size: 16px; line-height: 24px; }
  .admin-actions {
    justify-content: space-between;
  }
  .admin-link {
    font-size: 18px;
    line-height: 32px;
  }
}
</style>