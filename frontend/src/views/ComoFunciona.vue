<script setup lang="ts">
/**
 * Página "Como funciona": o caminho do cliente e o do prestador, lado a lado,
 * do primeiro acesso até a avaliação do serviço concluído.
 */
import { useSessaoStore } from '../stores/sessao'
import PublicNav from '../components/PublicNav.vue'

const sessao = useSessaoStore()

interface Passo {
  titulo: string
  texto: string
}

const colunas: { titulo: string; icone: string; resumo: string; passos: Passo[] }[] = [
  {
    titulo: 'Para o cliente',
    icone: 'fa-search',
    resumo: 'Encontre um prestador pela reputação e contrate com tudo registrado.',
    passos: [
      {
        titulo: 'Busque sem cadastro',
        texto: 'Pesquise por serviço e cidade e compare nota, serviços concluídos e portfólio.',
      },
      {
        titulo: 'Crie sua conta',
        texto: 'Confirme o e-mail para poder conversar com os prestadores.',
      },
      {
        titulo: 'Converse pelo chat',
        texto: 'O primeiro contato acontece no Mitra, e o histórico fica registrado.',
      },
      {
        titulo: 'Combine a proposta',
        texto:
          'Serviço, local, data e valor estimado. Os dois aceitam a mesma versão; se alguém alterar, o outro aceita de novo.',
      },
      {
        titulo: 'Receba o serviço',
        texto: 'O trabalho é feito fora da plataforma, como foi combinado.',
      },
      {
        titulo: 'Confirme a conclusão',
        texto: 'Você e o prestador confirmam que o serviço terminou, com o valor final.',
      },
      {
        titulo: 'Avalie o prestador',
        texto: 'Dê uma nota de 1 a 5 e deixe um comentário, em até 30 dias.',
      },
    ],
  },
  {
    titulo: 'Para o prestador',
    icone: 'fa-wrench',
    resumo: 'Seja encontrado pelo bom trabalho, sem pagar por posição.',
    passos: [
      {
        titulo: 'Crie sua conta de prestador',
        texto: 'Confirme o e-mail para poder responder e propor serviços.',
      },
      {
        titulo: 'Monte sua vitrine',
        texto: 'Escolha até três serviços, conte sobre você e informe sua faixa de preço.',
      },
      {
        titulo: 'Mostre seu trabalho',
        texto: 'Adicione até dez fotos no portfólio e, se tiver, valide seu CNPJ para ganhar o selo.',
      },
      {
        titulo: 'Apareça na busca',
        texto:
          'Sua posição depende da reputação: nota, quantidade de avaliações e atividade recente.',
      },
      {
        titulo: 'Converse e combine',
        texto: 'Responda pelo chat e registre ou aceite a proposta com o cliente.',
      },
      {
        titulo: 'Execute e confirme',
        texto: 'Depois do serviço, confirme a conclusão com o valor cobrado.',
      },
      {
        titulo: 'Construa sua reputação',
        texto: 'A avaliação do cliente entra na sua nota, e você pode responder uma vez.',
      },
    ],
  },
]
</script>

<template>
  <div class="min-h-screen bg-bg">
    <PublicNav />

    <section class="px-5 py-8 md:px-16 md:py-14">
      <div class="mono mb-3">Como funciona</div>
      <h1 class="max-w-[720px] text-[28px] font-semibold leading-tight md:text-[40px]">
        Do primeiro acesso ao serviço avaliado
      </h1>
      <p class="mt-3 max-w-[640px] text-[15px] leading-[1.6] text-ink-soft">
        No Mitra, a ordem da busca vem da reputação construída na plataforma, e cada avaliação nasce
        de uma contratação confirmada pelos dois lados.
      </p>

      <div class="mt-8 grid gap-6 md:mt-10 md:grid-cols-2 md:gap-8">
        <article
          v-for="coluna in colunas"
          :key="coluna.titulo"
          class="rounded-2xl border border-rule bg-surface p-6 md:p-8"
        >
          <div class="flex items-center gap-3">
            <span
              class="flex h-10 w-10 items-center justify-center rounded-lg bg-gold-soft text-gold-ink"
            >
              <i :class="['fa text-lg', coluna.icone]"></i>
            </span>
            <h2 class="text-xl font-semibold">{{ coluna.titulo }}</h2>
          </div>
          <p class="mt-2 text-[13px] text-muted">{{ coluna.resumo }}</p>

          <!-- Linha do tempo vertical -->
          <ol class="mt-6 ml-1.5 border-l-2 border-rule">
            <li
              v-for="(passo, i) in coluna.passos"
              :key="passo.titulo"
              class="relative pb-6 pl-6 last:pb-0"
            >
              <span
                :class="[
                  'absolute top-1 -left-[7px] h-3 w-3 rounded-full border-2 border-surface',
                  i === coluna.passos.length - 1 ? 'bg-gold' : 'bg-ink',
                ]"
              ></span>
              <div class="text-base font-semibold">{{ passo.titulo }}</div>
              <div class="mt-0.5 text-[13px] leading-[1.5] text-ink-soft">{{ passo.texto }}</div>
            </li>
          </ol>
        </article>
      </div>

      <div class="mt-8 flex flex-wrap gap-3 md:mt-10">
        <router-link
          to="/buscar"
          class="rounded-lg bg-gold px-5 py-3 text-sm font-semibold text-ink hover:opacity-90"
        >
          Buscar prestadores
        </router-link>
        <router-link
          v-if="!sessao.logado"
          to="/register"
          class="rounded-lg border border-rule px-5 py-3 text-sm font-medium hover:bg-surface"
        >
          Criar conta
        </router-link>
      </div>
    </section>
  </div>
</template>
