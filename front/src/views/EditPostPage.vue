<template>
  <div class="create-post-wrapper">
    <div class="create-post-container">
      <h1>РЕДАГУВАННЯ ПУБЛІКАЦІЇ</h1>

      <form class="create-post-form" @submit.prevent="handleUpdate">
        <div class="form-grid">

          <div class="image-uploader">
            <input
                type="file"
                @change="handleFileUpload"
                ref="fileInput"
                accept="image/*"
                hidden
            />
            <div
                class="uploader-box"
                @click="triggerFileUpload"
                @dragover.prevent
                @drop.prevent="handleFileDrop"
            >
              <img v-if="imageUrl" :src="imageUrl" class="preview-image" alt="Preview"/>
              <span v-else class="upload-prompt">завантажити фото</span>
            </div>
          </div>

          <div class="text-inputs">
            <div class="title-input-wrapper">
              <input
                  type="text"
                  v-model="title"
                  placeholder="Заголовок"
                  class="title-input"
              />
            </div>

            <div class="editor-wrapper" v-if="editor">
              <EditorContent :editor="editor" />
            </div>

            <div class="toolbar" v-if="editor">
              <div class="toolbar-left">
                <div class="toolbar-group toolbar-group-format">
                  <button
                      type="button"
                      @click.prevent="editor.chain().focus().toggleBold().run()"
                      :class="{ 'is-active': editor.isActive('bold') }"
                      class="toolbar-button">
                    <img src="@/assets/Icon_text-bold.png" alt="Bold">
                  </button>
                  <button
                      type="button"
                      @click.prevent="editor.chain().focus().toggleItalic().run()"
                      :class="{ 'is-active': editor.isActive('italic') }"
                      class="toolbar-button">
                    <img src="@/assets/Icon_text-italic.png" alt="Italic">
                  </button>
                  <button
                      type="button"
                      @click.prevent="editor.chain().focus().toggleUnderline().run()"
                      :class="{ 'is-active': editor.isActive('underline') }"
                      class="toolbar-button">
                    <img src="@/assets/Icon.png" alt="Underline">
                  </button>
                </div>
                <div class="toolbar-group toolbar-group-list">
                  <button
                      type="button"
                      @click.prevent="editor.chain().focus().toggleBulletList().run()"
                      :class="{ 'is-active': editor.isActive('bulletList') }"
                      class="toolbar-button">
                    <img src="@/assets/Icon_list-bulleted.png" alt="List">
                  </button>
                  <button
                      type="button"
                      @click.prevent="editor.chain().focus().toggleOrderedList().run()"
                      :class="{ 'is-active': editor.isActive('orderedList') }"
                      class="toolbar-button">
                    <img src="@/assets/Icon_list-numbered.png" alt="Numbered List">
                  </button>
                </div>
                <div class="toolbar-group toolbar-group-quote">
                  <button
                      type="button"
                      @click.prevent="editor.chain().focus().toggleBlockquote().run()"
                      :class="{ 'is-active': editor.isActive('blockquote') }"
                      class="toolbar-button">
                    <img src="@/assets/ic_quotes.png" alt="Quote">
                  </button>
                </div>
              </div>

              <div class="toolbar-right">
                <div class="toolbar-group toolbar-group-history">
                  <button
                      type="button"
                      @click.prevent="editor.chain().focus().undo().run()"
                      :disabled="!editor.can().undo()"
                      class="toolbar-button">
                    <img src="@/assets/ic_back.png" alt="Undo">
                  </button>
                  <button
                      type="button"
                      @click.prevent="editor.chain().focus().redo().run()"
                      :disabled="!editor.can().redo()"
                      class="toolbar-button">
                    <img src="@/assets/ic_forward.png" alt="Redo">
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="form-navigation">
          <router-link to="/admin/blog" class="nav-link">НАЗАД</router-link>
          <button type="submit" class="nav-link publish-button">ОНОВИТИ</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, onBeforeUnmount, onMounted } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import axios from 'axios';

import { useEditor, EditorContent } from '@tiptap/vue-3';
import StarterKit from '@tiptap/starter-kit';
import Underline from '@tiptap/extension-underline';
import Placeholder from '@tiptap/extension-placeholder';

const router = useRouter();
const route = useRoute();
const postId = ref(route.params.id);

const title = ref('');
const content = ref('');
const imageFile = ref(null);
const imageUrl = ref(null);
const fileInput = ref(null);
const oldPhotoPath = ref(null);

const editor = useEditor({
  content: '',
  extensions: [
    StarterKit.configure({
      bold: true,
      italic: true,
      bulletList: true,
      orderedList: true,
      blockquote: true,
    }),
    Underline,
    Placeholder.configure({
      placeholder: 'Текст...',
    }),
  ],
  onUpdate: ({ editor }) => {
    content.value = editor.isEmpty ? '' : editor.getHTML();
  },
  editable: false,
});

onMounted(async () => {
  try {
    const response = await axios.get(`http://localhost:8000/posts/${postId.value}`);
    const post = response.data;

    title.value = post.title;
    content.value = post.text;

    if (editor.value) {
      editor.value.commands.setContent(post.text);
      editor.value.setOptions({ editable: true });
    }

    imageUrl.value = `http://localhost:8000/${post.photo_path}`;
    oldPhotoPath.value = post.photo_path;

  } catch (error) {
    console.error("Помилка завантаження поста:", error);
    alert('Не вдалося завантажити пост для редагування.');
    router.push('/admin/blog');
  }
});

onBeforeUnmount(() => {
  if (editor.value) {
    editor.value.destroy();
  }
});


const processFile = (file) => {
  if (!file || !file.type.startsWith('image/')) {
    alert('Будь ласка, оберіть файл зображення.');
    return;
  }
  imageFile.value = file;
  const reader = new FileReader();
  reader.onload = (e) => {
    imageUrl.value = e.target.result;
  };
  reader.readAsDataURL(file);
};

const triggerFileUpload = () => { fileInput.value.click(); };
const handleFileUpload = (event) => { processFile(event.target.files[0]); };
const handleFileDrop = (event) => { processFile(event.dataTransfer.files[0]); };

const handleUpdate = async () => {
  if (!title.value || !content.value) {
    alert('Заголовок та текст не можуть бути порожніми.');
    return;
  }

  const formData = new FormData();
  formData.append('title', title.value);
  formData.append('text', content.value);

  if (imageFile.value) {
    formData.append('file', imageFile.value);
  } else {
    formData.append('existing_photo_path', oldPhotoPath.value);
  }

  try {
    const token = localStorage.getItem('accessToken');
    if (!token) {
      alert('Ви не авторизовані.');
      router.push('/apanel');
      return;
    }

    await axios.put(`http://localhost:8000/posts/${postId.value}`, formData, {
      headers: {
        'Authorization': `Bearer ${token}`,
      }
    });

    await router.push('/admin/post-edited');

  } catch (error) {
    console.error("Помилка при оновленні публікації:", error);
    if (error.response && error.response.status === 401) {
      alert('Сесія застаріла. Будь ласка, увійдіть знову.');
      router.push('/apanel');
    } else {
      alert('Сталася помилка при оновленні публікації.');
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
.create-post-wrapper {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  padding: 64px 40px 80px 40px;
  background-color: #fff;
  color: #000;
}
.create-post-container { max-width: 1440px; margin: 0 auto; }
h1 {
  font-weight: 500; font-size: 32px; line-height: 42px;
  text-transform: uppercase; color: #000000; margin: 0 0 56px 0;
}
.form-grid {
  display: grid; grid-template-columns: 437px 1fr;
  gap: 24px; margin-bottom: 40px;
}
.image-uploader { width: 100%; }
.uploader-box {
  width: 437px; height: 220px; border: 2px solid #888888;
  border-radius: 12px; display: flex; justify-content: center;
  align-items: center; cursor: pointer; overflow: hidden;
  transition: border-color 0.3s ease;
}
.uploader-box:hover { border-color: #307FE2; }
.upload-prompt {
  font-weight: 500; font-size: 20px; line-height: 36px;
  color: #307FE2; text-decoration: underline;
}
.preview-image { width: 100%; height: 100%; object-fit: cover; }
.text-inputs { display: flex; flex-direction: column; gap: 10px; }
.title-input-wrapper {
  width: 100%; border: 2px solid #888888;
  border-radius: 12px; background-color: #fff;
}
.title-input {
  width: 100%; border: none; background: transparent;
  outline: none; padding: 16px 24px; box-sizing: border-box;
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  font-weight: 500; font-size: 24px; color: #000;
}
.title-input::placeholder { color: #888888; font-weight: 500; font-size: 24px; }
.editor-wrapper {
  width: 100%; height: 238px; border: 2px solid #888888;
  border-radius: 12px; background-color: #fff;
  overflow: hidden; display: flex;
}
:deep(.ProseMirror) {
  width: 100%; height: 100%; border: none; background: transparent;
  outline: none; padding: 24px; box-sizing: border-box;
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  font-weight: 500; font-size: 18px; color: #000; overflow-y: auto;
}
:deep(.ProseMirror:focus) { outline: none; }
:deep(.ProseMirror p.is-editor-empty:first-child::before) {
  content: attr(data-placeholder); float: left; color: #888888;
  font-weight: 500; font-size: 18px; pointer-events: none; height: 0;
}
:deep(.ProseMirror ul), :deep(.ProseMirror ol) { padding-left: 24px; margin: 10px 0; }
:deep(.ProseMirror blockquote) {
  border-left: 3px solid #ccc; padding-left: 12px;
  margin: 10px 0; font-style: italic;
}
.toolbar {
  display: flex; justify-content: space-between; align-items: center;
  height: auto; min-height: 32px; width: 100%; max-width: 898px;
  padding: 0; flex-wrap: wrap; gap: 10px;
}
.toolbar-left { display: flex; align-items: center; gap: 76px; flex-wrap: wrap; }
.toolbar-group { display: flex; align-items: center; }
.toolbar-group-format, .toolbar-group-list { gap: 22px; }
.toolbar-group-history { gap: 12px; }
.toolbar-button {
  background: none; border: none; cursor: pointer; padding: 4px;
  display: flex; align-items: center; justify-content: center;
  border-radius: 4px; transition: background-color 0.2s ease;
}
.toolbar-button:hover:not(:disabled) { background-color: #f0f0f0; }
.toolbar-button img { display: block; }
.toolbar-button.is-active { background-color: #e0e0e0; }
.toolbar-button:disabled { opacity: 0.5; cursor: not-allowed; }
.form-navigation {
  display: flex; justify-content: space-between;
  align-items: center; max-width: 1353px;
}
.nav-link {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  font-weight: 500; font-size: 20px; line-height: 36px;
  color: #307FE2; text-decoration: underline; text-transform: uppercase;
}
.publish-button {
  background: none; border: none; cursor: pointer; padding: 0;
}
@media (max-width: 1023.98px) {
  .create-post-wrapper { padding: 89px 24px 80px 24px; }
  h1 { margin-top: 36px; margin-bottom: 28px; font-size: 24px; line-height: 27px; }
  .form-grid { grid-template-columns: 1fr; gap: 16px; margin-bottom: 24px; }
  .uploader-box { width: 100%; height: 220px; }
  .text-inputs { gap: 0; }
  .title-input-wrapper { margin-bottom: 16px; }
  .title-input { padding: 16px 9px; font-size: 20px; }
  .title-input::placeholder { font-size: 20px; }
  .editor-wrapper { height: 104px; margin-bottom: 20px; }
  :deep(.ProseMirror) { padding: 12px 9px; font-size: 16px; }
  :deep(.ProseMirror p.is-editor-empty:first-child::before) { font-size: 16px; }
  .toolbar { max-width: 100%; }
  .toolbar-left { gap: 22px; }
  .toolbar-group-format, .toolbar-group-list { gap: 16px; }
  .toolbar-group-history { gap: 12px; }
  .form-navigation { max-width: 100%; }
}
@media (max-width: 767.98px) {
  .create-post-wrapper { padding-left: 20px; padding-right: 20px; }
  .toolbar { flex-wrap: wrap; gap: 10px; }
  .toolbar-left { flex-wrap: wrap; gap: 20px; }
  .toolbar-group-format, .toolbar-group-list { gap: 8px; }
  .toolbar-group-history { gap: 12px; }
  .nav-link { font-size: 18px; line-height: 32px; }
}
</style>