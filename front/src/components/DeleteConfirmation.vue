<template>
  <div class="modal-overlay" @click.self="$emit('cancel')">

    <div class="modal-content">
      <h3>ПІДТВЕРДЖЕННЯ</h3>
      <p>Ви впевнені, що хочете видалити цю публікацію?</p>

      <div class="modal-actions">
        <button class="modal-button cancel-button" @click="$emit('cancel')">
          СКАСУВАТИ
        </button>
        <button class="modal-button delete-button" @click="$emit('confirm')">
          ТАК, ВИДАЛИТИ
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
defineEmits(['cancel', 'confirm']);
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background-color: rgba(0, 0, 0, 0.6);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
}

.modal-content {
  background-color: #fff;
  padding: 24px 32px;
  border-radius: 12px;
  width: 100%;
  max-width: 400px;
  box-shadow: 0 5px 20px rgba(0,0,0,0.2);
  display: flex;
  flex-direction: column;
  gap: 16px;
}

h3 {
  font-size: 24px;
  line-height: 27px;
  font-weight: 500;
  color: #000;
  text-transform: uppercase;
  margin: 0;
  text-align: center;
}

p {
  font-size: 18px;
  line-height: 24px;
  font-weight: 500;
  color: #000;
  margin: 0;
  text-align: center;
}

.modal-actions {
  display: flex;
  gap: 16px;
  margin-top: 16px;
}

.modal-button {
  flex: 1;
  height: 48px;
  border-radius: 8px;
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  font-size: 18px;
  line-height: 26px;
  font-weight: 500;
  text-transform: uppercase;
  cursor: pointer;
  transition: opacity 0.3s ease;
}
.modal-button:hover {
  opacity: 0.9;
}

.cancel-button {
  background-color: #f0f0f0;
  border: 1px solid #888;
  color: #000;
}

.delete-button {
  background-color: #D92626;
  border: none;
  color: #fff;
}
</style>