<script setup lang="ts">
/**
 * Termos de uso e Política de Privacidade (RF-DP-01). Texto genérico da versão
 * piloto; aberto a partir do aceite no cadastro, em outra aba.
 */
import PublicNav from '../components/PublicNav.vue'
import TextoTermos from '../components/TextoTermos.vue'
</script>

<template>
  <div class="min-h-screen bg-bg">
    <PublicNav />

    <main class="px-5 py-8 md:px-16 md:py-14">
      <div class="mx-auto max-w-[760px]">
        <div class="mono mb-3">Versão piloto · Rio Grande, RS</div>
        <h1 class="text-[28px] font-semibold leading-tight md:text-[36px]">
          Termos de uso e Política de Privacidade
        </h1>
        <nav class="mt-4 flex flex-wrap gap-4 text-[13px]">
          <a href="#termos" class="underline underline-offset-[3px]">Termos de uso</a>
          <a href="#privacidade" class="underline underline-offset-[3px]">Política de Privacidade</a>
        </nav>

        <TextoTermos class="mt-8" />
      </div>
    </main>
  </div>
</template>
