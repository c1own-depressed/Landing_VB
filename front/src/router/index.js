import { createRouter, createWebHistory } from 'vue-router';

import HomeView from '../views/HomeView.vue';
import CashbackPage from '../views/CashbackPage.vue';
import JobsPage from '../views/JobsPage.vue';
import FeedbackPage from "@/views/FeedbackPage.vue";
import ContactPage from "../views/ContactPage.vue";
import BlogPage from "../views/BlogPage.vue";
import BlogPostPage from "@/views/BlogPostPage.vue";
import StoreLocatorPage from "@/views/StoreLocatorPage.vue";
import APanelLoginPage from "../views/APanelLoginPage.vue";

import CreatePostPage from '../views/CreatePostPage.vue';
import EditPostPage from '../views/EditPostPage.vue';
import PostPublishedPage from '../views/PostPublishedPage.vue';
import PostEditedPage from '../views/PostEditedPage.vue';
import PostDeletedPage from '../views/PostDeletedPage.vue';

const requireAuth = (to, from, next) => {
    if (localStorage.getItem('accessToken')) {
        next();
    } else {
        next('/apanel');
    }
};

const publicRoutes = [
    { path: '/', name: 'home', component: HomeView },
    { path: '/cashback', name: 'cashback', component: CashbackPage },
    { path: '/jobs', name: 'jobs', component: JobsPage },
    { path: '/feedback', name: 'feedback', component: FeedbackPage },
    { path: '/contacts', name: 'contacts', component: ContactPage },
    { path: '/blog', name: 'blog', component: BlogPage },
    { path: '/blogpost/:id', name: 'blogpost', component: BlogPostPage },
    { path: '/apanel', name: 'apanel', component: APanelLoginPage },
    { path: '/shops', name: 'shops', component: StoreLocatorPage },
];

const adminRoutes = [
    {
        path: '/admin/create-post',
        name: 'create-post',
        component: CreatePostPage,
        beforeEnter: requireAuth
    },
    {
        path: '/admin/edit-post/:id',
        name: 'edit-post',
        component: EditPostPage,
        beforeEnter: requireAuth
    },
    {
        path: '/admin/post-published',
        name: 'post-published',
        component: PostPublishedPage,
        beforeEnter: requireAuth
    },
    {
        path: '/admin/post-edited',
        name: 'post-edited',
        component: PostEditedPage,
        beforeEnter: requireAuth
    },
    {
        path: '/admin/post-deleted',
        name: 'post-deleted',
        component: PostDeletedPage,
        beforeEnter: requireAuth
    },
];

const router = createRouter({
    history: createWebHistory(import.meta.env.BASE_URL),
    routes: [
        ...publicRoutes,
        ...adminRoutes
    ]
});

export default router;