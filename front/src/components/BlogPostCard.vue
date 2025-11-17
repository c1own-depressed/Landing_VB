<template>
  <router-link :to="`/blogpost/${id}`" class="card-link">
    <article class="post-card">
      <img :src="image" alt="" class="post-image" />
      <div class="post-content">
        <h3 class="post-title">{{ title }}</h3>
        <div class="post-meta">
          <span class="details-link">Детальніше</span>
          <span class="post-date">{{ date }}</span>
        </div>
      </div>
    </article>
  </router-link>
</template>

<script setup>
defineProps({
  id: Number,
  image: String,
  title: String,
  date: String
});
</script>

<style scoped>
.card-link {
  text-decoration: none;
  color: inherit;
  display: block;
}


.post-card {
  width: 100%;
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.post-image {
  width: 100%;
  height: 224px;
  border-radius: 12px;
  object-fit: cover;
}

.post-content { display: flex; flex-direction: column; gap: 4px; }
.post-title { margin: 0; font-size: 24px; line-height: 27px; font-weight: 500; color: #000000; text-transform: uppercase; }
.post-meta { display: flex; justify-content: space-between; align-items: center; }
.details-link {
  font-size: 18px;
  line-height: 24px;
  font-weight: 500;
  color: #307FE2;
  text-decoration: underline;
  transition: color 0.3s ease;
}
.post-date { font-size: 18px; line-height: 24px; font-weight: 500; color: #888888; }

@media (min-width: 768px) and (max-width: 1023px) {
  .post-card {
    flex: 1;
    min-width: 0;
  }
}
</style>