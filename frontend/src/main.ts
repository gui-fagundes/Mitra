import { createApp } from 'vue'
import { createPinia } from 'pinia'
import 'font-awesome/css/font-awesome.min.css'
import './style.css'
import App from './App.vue'
import router from './router'
import { aoExpirarSessao } from './api/client'
import { contaApi } from './api/conta'
import { useSessaoStore } from './stores/sessao'

const app = createApp(App).use(createPinia()).use(router)
const sessao = useSessaoStore()

// Token expirado: some o usuário guardado no navegador e, se a tela exige login,
// manda para o login com redirect para onde estava.
aoExpirarSessao(async () => {
  if (!sessao.logado) return
  sessao.limparUsuario()
  await router.isReady()
  const atual = router.currentRoute.value
  if (atual.meta.requiresAuth) {
    router.replace({ name: 'login', query: { redirect: atual.fullPath } })
  }
})

// O usuário em localStorage pode ser de uma sessão que já expirou: confere com a
// API ao abrir o site. Um 401 cai no tratamento acima; falha de rede mantém o que há.
if (sessao.logado) {
  contaApi
    .obter()
    .then((usuario) => sessao.definirUsuario(usuario))
    .catch(() => {})
}

app.mount('#app')
