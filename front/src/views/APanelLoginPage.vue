<template>
  <div class="login-wrapper">
    <form class="login-form" @submit.prevent="handleLogin">
      <h1>ВХІД</h1>

      <div class="input-group">
        <label for="username">ІМ'Я КОРИСТУВАЧА</label>
        <input id="username" type="text" placeholder="Ім'я" v-model="username" />
      </div>

      <div class="input-group">
        <label for="password">ПАРОЛЬ</label>
        <div class="password-wrapper">
          <input
              id="password"
              :type="passwordFieldType"
              placeholder="Пароль"
              v-model="password"
          />
          <button type="button" class="toggle-password" @click="togglePasswordVisibility">
            <svg width="22" height="15" viewBox="0 0 22 15" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M11 0.5C6 0.5 1.73 3.61 0 7.5C1.73 11.39 6 14.5 11 14.5C16 14.5 20.27 11.39 22 7.5C20.27 3.61 16 0.5 11 0.5ZM11 12.5C8.24 12.5 6 10.26 6 7.5C6 4.74 8.24 2.5 11 2.5C13.76 2.5 16 4.74 16 7.5C16 10.26 13.76 12.5 11 12.5ZM11 4.5C9.34 4.5 8 5.84 8 7.5C8 9.16 9.34 10.5 11 10.5C12.66 10.5 14 9.16 14 7.5C14 5.84 12.66 4.5 11 4.5Z" :fill="isPasswordVisible ? '#000000' : '#888888'"/>
            </svg>
          </button>
        </div>
      </div>

      <div class="options-group">
        <label class="checkbox-label">
          <input type="checkbox" v-model="rememberMe" />
          <span class="custom-checkbox"></span>
          Запам'ятати мене
        </label>
      </div>

      <div v-if="loginError" class="error-message">{{ loginError }}</div>

      <button type="submit" class="submit-button">УВІЙТИ</button>
    </form>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import axios from 'axios';
import { useRouter } from 'vue-router';

const router = useRouter();

const username = ref('');
const password = ref('');
const rememberMe = ref(false);
const isPasswordVisible = ref(false);
const loginError = ref('');

const passwordFieldType = computed(() =>
    isPasswordVisible.value ? 'text' : 'password'
);

const togglePasswordVisibility = () => {
  isPasswordVisible.value = !isPasswordVisible.value;
};

const handleLogin = async () => {
  loginError.value = '';
  const params = new URLSearchParams();
  params.append('username', username.value);
  params.append('password', password.value);

  try {
    const response = await axios.post('http://127.0.0.1:8000/login', params);
    const accessToken = response.data.access_token;
    localStorage.setItem('accessToken', accessToken);
    axios.defaults.headers.common['Authorization'] = `Bearer ${accessToken}`;

    await router.push('/');

  } catch (error) {
    if (error.response && error.response.status === 401) {
      loginError.value = 'Неправильне ім\'я користувача або пароль. Будь ласка, спробуйте ще раз.';
    } else {
      loginError.value = 'Сталася помилка. Спробуйте пізніше.';
    }
    console.error("Помилка логіну:", error);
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
.login-wrapper {
  font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif;
  display: flex;
  justify-content: center;
  padding: 100px 40px 80px;
  background-color: #fff;
}
.login-form { width: 438px; display: flex; flex-direction: column; }
h1 { font-weight: 500; font-size: 32px; line-height: 42px; color: #000; text-transform: uppercase; margin: 0 0 40px 0; text-align: center; }
.input-group { width: 100%; margin-bottom: 20px; }
label { display: block; font-weight: 500; font-size: 18px; line-height: 26px; color: #000; text-transform: uppercase; }
input[type="text"], input[type="password"] { width: 100%; height: auto; padding: 12px 0 8px 0; border: none; border-bottom: 2px solid #000; border-radius: 0; font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif; font-weight: 500; font-size: 18px; color: #000; box-sizing: border-box; background: transparent; }
input::placeholder { font-weight: 500; font-size: 18px; color: #888888; }
input:focus { outline: none; }
.password-wrapper { position: relative; width: 100%; }
.toggle-password { position: absolute; top: 50%; right: 0; transform: translateY(-50%); background: none; border: none; cursor: pointer; padding: 5px; display: flex; align-items: center; }
.toggle-password svg path { transition: fill 0.2s ease-in-out; }

.options-group { width: 100%; margin-top: 12px; margin-bottom: 12px; }
.checkbox-label { display: flex; align-items: center; font-size: 18px; line-height: 24px; font-weight: 500; cursor: pointer; user-select: none; color: #888888; text-transform: none; }
.checkbox-label input[type="checkbox"] { display: none; }
.custom-checkbox { width: 22px; height: 22px; border: 1.5px solid #888888; border-radius: 1px; margin-right: 10px; display: flex; align-items: center; justify-content: center; transition: border-color 0.2s ease-in-out; position: relative; }
.checkbox-label input[type="checkbox"]:checked + .custom-checkbox { border-color: #000; }
.checkbox-label input[type="checkbox"]:checked + .custom-checkbox::after { content: ''; position: absolute; left: 6px; top: 2px; width: 6px; height: 12px; border: solid #000; border-width: 0 2.5px 2.5px 0; transform: rotate(45deg); }
.submit-button { width: 100%; height: 48px; background-color: #000; color: #fff; border: none; border-radius: 8px; font-family: 'HelveticaNeue LT CYR 67 MedCn', sans-serif; font-size: 18px; line-height: 26px; font-weight: 500; text-transform: uppercase; cursor: pointer; transition: opacity 0.3s ease; }
.submit-button:hover { opacity: 0.9; }


.error-message {
  color: #D92626;
  text-align: left;
  font-size: 18px;
  line-height: 24px;
  font-weight: 500;
  margin-bottom: 32px;
}

@media (max-width: 1024px) {
  .login-wrapper { padding: calc(103px + 64px) 24px 64px; align-items: flex-start; }
}
@media (max-width: 768px) {
  .login-wrapper { padding: 205px 20px 64px; }
  .login-form { width: 100%; }
  h1 { font-size: 24px; line-height: 27px; margin-bottom: 34px; }
  .input-group { margin-bottom: 28px; }
  label { font-size: 18px; line-height: 26px; }
  input[type="text"], input[type="password"] { font-size: 18px; padding-bottom: 11px; }
  input::placeholder { font-size: 18px; }
  .options-group { margin-top: 14px; margin-bottom: 14px; }
  .checkbox-label { font-size: 18px; line-height: 24px; }
  .submit-button { font-size: 18px; line-height: 26px; }
  .error-message {
    font-size: 14px;
    line-height: 20px;
    margin-bottom: 34px;
  }
}
</style>