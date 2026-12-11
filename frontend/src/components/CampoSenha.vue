<script setup lang="ts">
/**
 * Campo de senha com botão para mostrar ou esconder o que foi digitado.
 * Atributos extras (required, minlength, autocomplete, placeholder) vão para o <input>.
 */
import { ref } from 'vue'

defineOptions({ inheritAttrs: false })

const senha = defineModel<string>({ required: true })
const visivel = ref(false)
</script>

<template>
  <div class="relative">
    <input
      v-model="senha"
      v-bind="$attrs"
      :type="visivel ? 'text' : 'password'"
      class="h-[46px] w-full rounded-lg border borda-campo bg-surface pr-11 pl-3 text-[15px] outline-none"
    />
    <button
      type="button"
      :aria-label="visivel ? 'Esconder senha' : 'Mostrar senha'"
      :aria-pressed="visivel"
      :title="visivel ? 'Esconder senha' : 'Mostrar senha'"
      class="absolute inset-y-0 right-0 flex w-11 items-center justify-center rounded-r-lg text-muted hover:text-ink"
      @click="visivel = !visivel"
    >
      <i :class="['fa text-[16px]', visivel ? 'fa-eye-slash' : 'fa-eye']"></i>
    </button>
  </div>
</template>
