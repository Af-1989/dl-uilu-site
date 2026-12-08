// Textos em portugues. A estrutura e a fonte do tipo `Dict`: o frances
// tem de ter exactamente as mesmas chaves. Nos titulos, `accent` e a
// palavra destacada a azul e sublinhada.
export const pt = {
  lang: 'pt',
  htmlLang: 'pt-AO',
  meta: {
    title:
      'DL UILU SERVICES | Serviços de informática e cibersegurança em Angola',
    description:
      'DL UILU SERVICES oferece serviços de informática e cibersegurança ' +
      'em Angola e França: redes, servidores, suporte técnico, VoIP, ' +
      'monitorização Zabbix, sinalização digital e agentes de IA para ' +
      'empresas.',
  },
  nav: {
    about: 'Sobre nós',
    services: 'Serviços',
    contact: 'Contacto',
    demos: 'Demos',
    menu: 'Menu',
    close: 'Fechar',
    skip: 'Saltar para o conteúdo',
    all: [
      { href: '#servicos', label: 'Serviços' },
      { href: '#solucoes', label: 'Soluções em detalhe' },
      { href: '#equipa', label: 'Sobre nós' },
      { href: '#como-trabalhamos', label: 'Como trabalhamos' },
      { href: '#para-quem', label: 'Para quem' },
      { href: '#projetos', label: 'Projetos' },
      { href: '#demos', label: 'Demonstrações' },
      { href: '#perguntas', label: 'Perguntas frequentes' },
      { href: '#contacto', label: 'Contacto' },
    ],
  },
  hero: {
    before: 'TI, cibersegurança e VoIP',
    accent: 'simples e fiáveis',
    after: 'para empresas em Angola e França',
    cta: 'Pedir orçamento',
    scroll: 'Descer para os serviços',
    tagStrong: 'O seu parceiro tecnológico',
    tagRest: 'em França e Angola.',
    tagEnd: 'Fale connosco!',
    alt:
      'Ilustração de uma cidade de servidores em vidro azul sobre uma ' +
      'plataforma',
    chips: [
      { icon: 'phone', title: 'Telefonia IP', sub: 'Issabel · Zabbix' },
      { icon: 'shield', title: 'Cibersegurança', sub: 'Wazuh · pfSense' },
      { icon: 'globe', title: 'França ⇄ Angola', sub: 'Remoto e presencial' },
    ],
  },
  services: {
    before: 'Soluções de TI',
    accent: 'à\u00a0medida',
    after: 'da sua empresa',
    intro:
      'Infraestrutura de redes, telefonia VoIP, sinalização digital, ' +
      'monitorização e agentes de IA, à distância ou nas suas ' +
      'instalações. Cada projeto é feito sob orçamento.',
    quote: 'Sob orçamento',
    items: [
      {
        id: 'voip',
        icon: 'phone',
        title: 'Telefonia IP e VoIP',
        text: 'Infraestrutura Issabel com monitorização Zabbix.',
        featured: true,
      },
      {
        id: 'lab',
        icon: 'shield',
        title: 'Laboratório de cibersegurança',
        text: 'Ambientes Kali, Windows Server, Wazuh e pfSense.',
        featured: false,
      },
      {
        id: 'infra',
        icon: 'server',
        title: 'Infraestrutura de TI',
        text: 'Servidores, redes, virtualização e cloud.',
        featured: false,
      },
      {
        id: 'ai',
        icon: 'bot',
        title: 'Agentes de IA',
        text: 'Agentes com OpenFlow e Claude Code para automatizar.',
        featured: true,
      },
      {
        id: 'monitoring',
        icon: 'activity',
        title: 'Supervisão',
        text: 'Monitorização com Zabbix, Grafana e Centreon.',
        featured: false,
      },
      {
        id: 'signage',
        icon: 'monitor',
        title: 'Sinalização digital',
        text: 'Ecrãs de sinalização digital nas suas instalações.',
        featured: false,
      },
    ],
  },
  solutions: {
    before: 'Veja como',
    accent: 'funciona',
    after: 'cada solução',
    intro:
      'Da central telefónica à supervisão da rede: instalamos, ' +
      'configuramos e acompanhamos cada solução na sua empresa.',
    quote: 'Pedir orçamento',
    items: [
      {
        id: 'voip',
        art: 'voip',
        label: 'Telefonia IP',
        title: 'Comunicações confiáveis e seguras',
        text:
          'Infraestrutura Issabel com monitorização Zabbix: a central ' +
          'telefónica da sua empresa, com ramais, extensões e chamadas ' +
          'sob controlo.',
        points: [
          'Configuração de extensões e utilizadores',
          'Gestão de chamadas e ramais',
          'Monitorização e controlo do sistema',
        ],
        vivid: true,
      },
      {
        id: 'lab',
        art: 'security',
        label: 'Cibersegurança',
        title: 'Um laboratório completo para formar e testar',
        text:
          'Acesso completo aos ambientes Kali, Windows Server, Wazuh e ' +
          'pfSense, para formações, treinos e testes em segurança.',
        points: [
          'Kali Linux e Windows Server',
          'Deteção de ameaças com Wazuh',
          'Firewall e segmentação com pfSense',
        ],
        vivid: false,
      },
      {
        id: 'monitoring',
        art: 'monitoring',
        label: 'Supervisão',
        title: 'A sua infraestrutura sempre à vista',
        text:
          'Supervisão das suas infraestruturas com Zabbix, Grafana e ' +
          'Centreon: servidores, rede e telefonia num só painel.',
        points: [
          'Painéis Grafana em tempo real',
          'Alertas Zabbix e Centreon',
          'Servidores, rede e VoIP',
        ],
        vivid: true,
      },
      {
        id: 'ai',
        art: 'agents',
        label: 'Agentes de IA',
        title: 'Agentes que automatizam o seu dia a dia',
        text:
          'Criação e manutenção de agentes de IA com OpenFlow e Claude Code ' +
          'para automatizar os seus processos.',
        points: [
          'Fluxos com OpenFlow',
          'Agentes com Claude Code',
          'Criação e manutenção',
        ],
        vivid: false,
      },
    ],
  },
  team: {
    before: 'Uma equipa técnica',
    accent: 'entre França e Angola',
    after: '',
    statementA:
      'Desenvolvemos soluções de cibersegurança, redes, sistemas ' +
      'informáticos, telefonia VoIP e suporte técnico. Trabalhamos à ' +
      'distância e',
    statementAccent: 'nas suas instalações',
    statementB: ', mediante disponibilidade.',
    alt: 'Ilustração de um centro de dados em vidro azul',
    cards: [
      {
        icon: 'award',
        title: 'Responsável técnico',
        text: 'Técnico superior em sistemas e redes informáticas',
        place: 'França',
      },
      {
        icon: 'school',
        title: 'Universidade Agostinho Neto',
        text: 'Profissionais diplomados',
        place: 'Angola',
      },
      {
        icon: 'school',
        title: 'Universidade Independente de Angola',
        text: 'Profissionais diplomados',
        place: 'Angola',
      },
      {
        icon: 'map',
        title: 'Colaboradores locais',
        text: 'Intervenções presenciais nas instalações dos clientes',
        place: 'Angola',
      },
    ],
  },
  stack: {
    before: '',
    accent: 'Tecnologias',
    after: 'com que trabalhamos',
  },
  numbers: [
    { value: '2', label: 'Países: França e Angola' },
    { value: '6', label: 'Áreas de serviço' },
    { value: '10', label: 'Tecnologias de referência' },
    { value: '100%', label: 'Projetos orçamentados à medida' },
  ],
  presence: {
    before: 'Presentes em',
    accent: 'dois países',
    after: '',
    text:
      'Prestamos serviços à distância e realizamos intervenções ' +
      'presenciais nas instalações dos clientes através dos nossos ' +
      'colaboradores locais, mediante disponibilidade.',
    alt: 'Globo com a ligação entre França e Angola',
    places: [
      {
        code: 'FR',
        name: 'França',
        role: 'Responsável técnico · suporte à distância',
      },
      {
        code: 'AO',
        name: 'Angola',
        role: 'Colaboradores locais · intervenções presenciais',
      },
    ],
  },
  process: {
    before: 'Como',
    accent: 'trabalhamos',
    after: '',
    intro: 'Do primeiro contacto ao acompanhamento, em quatro passos.',
    steps: [
      {
        icon: 'message',
        title: 'Contacto',
        text: 'Fale connosco por WhatsApp ou e-mail e conte-nos o que precisa.',
      },
      {
        icon: 'file',
        title: 'Orçamento',
        text: 'Analisamos o seu caso e enviamos uma proposta à medida.',
      },
      {
        icon: 'wrench',
        title: 'Implementação',
        text: 'Instalamos à distância ou nas suas instalações, com a equipa local.',
      },
      {
        icon: 'headset',
        title: 'Acompanhamento',
        text: 'Supervisão e suporte técnico depois da entrega.',
      },
    ],
  },
  audience: {
    before: 'Soluções pensadas',
    accent: 'para si.',
    after: '',
    prev: 'Anterior',
    goto: 'Ir para o slide',
    next: 'Seguinte',
    items: [
      {
        icon: 'school',
        title: 'Centros de formação',
        lead: 'Labs prontos para ensinar e testar.',
        text:
          'Labs de cibersegurança, ambientes virtualizados e acesso ' +
          'remoto para estudantes e formadores.',
      },
      {
        icon: 'building',
        title: 'TPE e microempresas',
        lead: 'A informática de uma grande empresa, à sua medida.',
        text:
          'Telefonia VoIP, monitorização Zabbix e infraestrutura ' +
          'informática adaptada às pequenas empresas.',
      },
      {
        icon: 'briefcase',
        title: 'Profissionais independentes',
        lead: 'Mais tempo para o que importa.',
        text:
          'Agentes de IA, automatização e soluções informáticas ' +
          'personalizadas para desenvolver a sua atividade.',
      },
    ],
  },
  work: {
    label: 'Projeto em destaque',
    name: 'Doutor Livre',
    before: 'Consultas médicas',
    accent: 'sem filas',
    after: ', em toda a Angola.',
    text:
      'Desenvolvemos o Doutor Livre, uma plataforma de marcação de ' +
      'consultas e teleconsulta: o paciente encontra o profissional de ' +
      'saúde, marca a consulta e fala com ele por vídeo; o médico gere ' +
      'a agenda, as notas e as receitas.',
    points: [
      'Android, iOS e web',
      'Videoconsulta com chat',
      'Receitas e notas clínicas',
    ],
    altHome: 'Ecrã inicial da aplicação Doutor Livre',
    altCall: 'Videoconsulta na aplicação Doutor Livre',
  },
  demos: {
    before: 'Descubra as nossas soluções',
    accent: 'em ação',
    after: '',
    text:
      'Solicite uma demonstração personalizada das nossas soluções VoIP, ' +
      'cibersegurança e agentes de IA.',
    cta: 'Solicitar uma demonstração',
    onRequest: 'Demonstração disponível a pedido',
    onRequestText:
      'Apresentamos esta solução numa sessão à distância, adaptada ao ' +
      'seu caso.',
    items: [
      { id: 'voip', icon: 'phone', title: 'Telefonia IP / Issabel' },
      { id: 'security', icon: 'shield', title: 'Cibersegurança' },
      { id: 'monitoring', icon: 'activity', title: 'Monitorização' },
      { id: 'infra', icon: 'server', title: 'Infraestrutura e data center' },
      { id: 'ai', icon: 'bot', title: 'Agentes de IA' },
    ],
    videoTitle: 'Demonstração: telefonia IP com Issabel',
  },
  faq: {
    before: 'Perguntas',
    accent: 'frequentes',
    after: '',
    text: 'Não encontra a resposta? Escreva-nos, respondemos rapidamente.',
    items: [
      {
        q: 'Trabalham apenas em Angola?',
        a:
          'Não. Estamos em França e em Angola e prestamos serviços à ' +
          'distância para empresas dos dois países.',
      },
      {
        q: 'Fazem intervenções nas instalações do cliente?',
        a:
          'Sim. Em Angola, os nossos colaboradores locais realizam ' +
          'intervenções presenciais, mediante disponibilidade.',
      },
      {
        q: 'Quanto custa um projeto?',
        a:
          'Cada projeto é feito sob orçamento. Conte-nos o que precisa ' +
          'por WhatsApp ou e-mail e enviamos uma proposta à medida.',
      },
      {
        q: 'Posso ver uma demonstração antes de decidir?',
        a:
          'Sim. Apresentamos as soluções VoIP, cibersegurança e agentes ' +
          'de IA numa sessão à distância, e pode já ver o vídeo da ' +
          'telefonia IP com Issabel.',
      },
      {
        q: 'A quem se destinam as vossas soluções?',
        a:
          'A centros de formação, TPE e microempresas e profissionais ' +
          'independentes que precisam de informática fiável.',
      },
      {
        q: 'Com que tecnologias trabalham?',
        a:
          'Issabel, Zabbix, Grafana, Centreon, Wazuh, pfSense, Kali ' +
          'Linux, Windows Server, Claude Code e OpenFlow, entre outras.',
      },
    ],
  },
  cta: {
    before: 'Quer saber como a nossa tecnologia pode',
    accent: 'ajudar',
    after: 'a sua empresa?',
    whatsapp: 'Falar no WhatsApp',
    email: 'Enviar e-mail',
    hello: 'Olá, gostaria de pedir um orçamento.',
    subject: 'Pedido de orçamento',
  },
  footer: {
    company: 'Empresa',
    services: 'Serviços',
    france: 'França',
    angola: 'Angola',
    slogan: 'Soluções profissionais para PME em França e Angola.',
    rights: 'Todos os direitos reservados',
    language: 'Idioma',
  },
} as const;

type Widen<T> = T extends string
  ? string
  : T extends boolean
    ? boolean
    : T extends readonly (infer U)[]
      ? readonly Widen<U>[]
      : { readonly [K in keyof T]: Widen<T[K]> };

export type Dict = Widen<typeof pt>;
