<script setup lang="ts">
/**
 * Termos de uso e Política de Privacidade (RF-DP-01). Texto genérico da versão
 * piloto; aberto a partir do aceite no cadastro, em outra aba.
 */
import PublicNav from '../components/PublicNav.vue'

interface Secao {
  titulo: string
  paragrafos: string[]
}

const termos: Secao[] = [
  {
    titulo: 'O que é o Mitra',
    paragrafos: [
      'O Mitra é uma plataforma que aproxima clientes e prestadores de serviços locais. A plataforma não presta os serviços anunciados, não intermedeia pagamentos e não é parte do acordo entre cliente e prestador.',
      'A ordem dos prestadores na busca depende da reputação construída na própria plataforma. Não existe posição paga.',
    ],
  },
  {
    titulo: 'Cadastro e conta',
    paragrafos: [
      'Para conversar com prestadores ou oferecer serviços, é preciso criar uma conta com informações verdadeiras e confirmar o e-mail. A conta é pessoal, e cada pessoa é responsável por manter a senha em sigilo.',
    ],
  },
  {
    titulo: 'Contratação e avaliação',
    paragrafos: [
      'O contato, a proposta e a conclusão do serviço são registrados no chat da plataforma. A avaliação só é liberada depois que cliente e prestador confirmam a conclusão, pode ser feita em até 30 dias e não pode ser editada. O prestador pode responder uma vez.',
      'Valores, prazos e a execução do serviço são combinados diretamente entre as partes, que respondem por eles.',
    ],
  },
  {
    titulo: 'Conduta',
    paragrafos: [
      'Não é permitido publicar conteúdo ofensivo, falso ou que viole direitos de terceiros, nem simular contratações para manipular avaliações. Contas que descumprirem estes termos podem ser suspensas.',
    ],
  },
  {
    titulo: 'Alterações',
    paragrafos: [
      'Estes termos podem ser atualizados. Mudanças relevantes serão comunicadas na plataforma.',
    ],
  },
]

const privacidade: Secao[] = [
  {
    titulo: 'Dados coletados',
    paragrafos: [
      'Nome, e-mail, cidade, telefone (opcional), senha (guardada apenas como hash) e, se você quiser, uma foto de perfil. Prestadores também informam descrição, faixa de preço, imagens do portfólio e, opcionalmente, CNPJ. A plataforma também registra as mensagens, as contratações, as avaliações e dados técnicos de acesso, como data e endereço IP.',
    ],
  },
  {
    titulo: 'Para que usamos',
    paragrafos: [
      'Para operar a conta, exibir o perfil público dos prestadores, ordenar a busca, registrar contratações e avaliações, enviar avisos por e-mail e garantir a segurança da plataforma. O CNPJ é consultado em base pública apenas para confirmar que está ativo.',
    ],
  },
  {
    titulo: 'Compartilhamento',
    paragrafos: [
      'Os dados não são vendidos. O perfil do prestador é público. Os dados são tratados apenas pelos serviços necessários ao funcionamento da plataforma, como a hospedagem e o envio de e-mails.',
    ],
  },
  {
    titulo: 'Cookies e guarda',
    paragrafos: [
      'A plataforma usa apenas o cookie de sessão, necessário para manter você conectado. Os registros de auditoria são guardados por 12 meses, e os registros de erro, por 90 dias.',
    ],
  },
  {
    titulo: 'Seus direitos',
    paragrafos: [
      'Conforme a Lei Geral de Proteção de Dados (Lei nº 13.709/2018), você pode acessar, corrigir e exportar seus dados. A exportação fica disponível na página da sua conta.',
    ],
  },
]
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

        <section
          id="termos"
          class="mt-8 scroll-mt-6 rounded-2xl border border-rule bg-surface p-6 md:p-8"
        >
          <h2 class="text-xl font-semibold">Termos de uso</h2>
          <div v-for="secao in termos" :key="secao.titulo" class="mt-5">
            <h3 class="text-base font-semibold">{{ secao.titulo }}</h3>
            <p
              v-for="(p, i) in secao.paragrafos"
              :key="i"
              class="mt-1.5 text-[14px] leading-[1.65] text-ink-soft"
            >
              {{ p }}
            </p>
          </div>
        </section>

        <section
          id="privacidade"
          class="mt-6 scroll-mt-6 rounded-2xl border border-rule bg-surface p-6 md:p-8"
        >
          <h2 class="text-xl font-semibold">Política de Privacidade</h2>
          <div v-for="secao in privacidade" :key="secao.titulo" class="mt-5">
            <h3 class="text-base font-semibold">{{ secao.titulo }}</h3>
            <p
              v-for="(p, i) in secao.paragrafos"
              :key="i"
              class="mt-1.5 text-[14px] leading-[1.65] text-ink-soft"
            >
              {{ p }}
            </p>
          </div>
        </section>
      </div>
    </main>
  </div>
</template>
