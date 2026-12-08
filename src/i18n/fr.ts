import type { Dict } from './pt';

// Espacos antes de : ; ? ! sao inseparaveis ( ), como manda a
// tipografia francesa.
export const fr: Dict = {
  lang: 'fr',
  htmlLang: 'fr',
  meta: {
    title: 'DL UILU SERVICES | Cybersécurité, VoIP et solutions IT',
    description:
      'DL UILU SERVICES : solutions IT, cybersécurité, téléphonie IP, ' +
      'supervision Zabbix et agents IA pour centres de formation, TPE et ' +
      'indépendants en France, en Angola et à distance.',
  },
  nav: {
    about: 'À propos',
    services: 'Services',
    contact: 'Contact',
    demos: 'Démos',
    menu: 'Menu',
    close: 'Fermer',
    skip: 'Aller au contenu',
    all: [
      { href: '#servicos', label: 'Services' },
      { href: '#solucoes', label: 'Solutions en détail' },
      { href: '#equipa', label: 'À propos' },
      { href: '#como-trabalhamos', label: 'Notre méthode' },
      { href: '#para-quem', label: 'Pour qui' },
      { href: '#projetos', label: 'Projets' },
      { href: '#demos', label: 'Démonstrations' },
      { href: '#perguntas', label: 'Questions fréquentes' },
      { href: '#contacto', label: 'Contact' },
    ],
  },
  hero: {
    before: 'IT, cybersécurité et VoIP',
    accent: 'simples et fiables',
    after: 'pour les entreprises en France et en Angola',
    cta: 'Demander un devis',
    scroll: 'Descendre vers les services',
    tagStrong: 'Votre partenaire technologique',
    tagRest: 'en France et en Angola.',
    tagEnd: 'Parlons-en !',
    alt:
      'Illustration d’une ville de serveurs en verre bleu sur une ' +
      'plateforme',
    chips: [
      { icon: 'phone', title: 'Téléphonie IP', sub: 'Issabel · Zabbix' },
      { icon: 'shield', title: 'Cybersécurité', sub: 'Wazuh · pfSense' },
      { icon: 'globe', title: 'France ⇄ Angola', sub: 'À distance et sur site' },
    ],
  },
  services: {
    before: 'Des solutions IT',
    accent: 'sur mesure',
    after: 'pour votre entreprise',
    intro:
      'Infrastructure, téléphonie IP, affichage dynamique, supervision ' +
      'et agents IA, à distance ou dans vos locaux. Chaque projet fait ' +
      'l’objet d’un devis.',
    quote: 'Sur devis',
    items: [
      {
        id: 'voip',
        icon: 'phone',
        title: 'Téléphonie IP et VoIP',
        text: 'Téléphonie Issabel avec supervision Zabbix.',
        featured: true,
      },
      {
        id: 'lab',
        icon: 'shield',
        title: 'Laboratoire de cybersécurité',
        text: 'Environnements Kali, Windows Server, Wazuh et pfSense.',
        featured: false,
      },
      {
        id: 'infra',
        icon: 'server',
        title: 'Infrastructure IT',
        text: 'Serveurs, réseaux, virtualisation et cloud.',
        featured: false,
      },
      {
        id: 'ai',
        icon: 'bot',
        title: 'Agents IA',
        text: 'Agents OpenFlow et Claude Code pour automatiser.',
        featured: true,
      },
      {
        id: 'monitoring',
        icon: 'activity',
        title: 'Supervision',
        text: 'Monitoring avec Zabbix, Grafana et Centreon.',
        featured: false,
      },
      {
        id: 'signage',
        icon: 'monitor',
        title: 'Affichage dynamique',
        text: 'Écrans d’affichage dynamique dans vos locaux.',
        featured: false,
      },
    ],
  },
  solutions: {
    before: 'Voyez comment',
    accent: 'fonctionne',
    after: 'chaque solution',
    intro:
      'Du standard téléphonique à la supervision du réseau : nous ' +
      'installons, configurons et suivons chaque solution chez vous.',
    quote: 'Demander un devis',
    items: [
      {
        id: 'voip',
        art: 'voip',
        label: 'Téléphonie IP',
        title: 'Des communications fiables et sécurisées',
        text:
          'Infrastructure Issabel avec supervision Zabbix : le standard ' +
          'téléphonique de votre entreprise, avec postes, extensions et ' +
          'appels sous contrôle.',
        points: [
          'Configuration des extensions et utilisateurs',
          'Gestion des appels et des postes',
          'Supervision et contrôle du système',
        ],
        vivid: true,
      },
      {
        id: 'lab',
        art: 'security',
        label: 'Cybersécurité',
        title: 'Un laboratoire complet pour former et tester',
        text:
          'Accès complet aux environnements Kali, Windows Server, Wazuh ' +
          'et pfSense, pour les formations, entraînements et tests.',
        points: [
          'Kali Linux et Windows Server',
          'Détection des menaces avec Wazuh',
          'Pare-feu et segmentation avec pfSense',
        ],
        vivid: false,
      },
      {
        id: 'monitoring',
        art: 'monitoring',
        label: 'Supervision',
        title: 'Votre infrastructure toujours sous les yeux',
        text:
          'Supervision de vos infrastructures avec Zabbix, Grafana et ' +
          'Centreon : serveurs, réseau et téléphonie dans un seul tableau.',
        points: [
          'Tableaux Grafana en temps réel',
          'Alertes Zabbix et Centreon',
          'Serveurs, réseau et VoIP',
        ],
        vivid: true,
      },
      {
        id: 'ai',
        art: 'agents',
        label: 'Agents IA',
        title: 'Des agents qui automatisent votre quotidien',
        text:
          'Création et maintenance d’agents IA avec OpenFlow et Claude ' +
          'Code pour automatiser vos processus.',
        points: [
          'Flux avec OpenFlow',
          'Agents avec Claude Code',
          'Création et maintenance',
        ],
        vivid: false,
      },
    ],
  },
  team: {
    before: 'Une équipe technique',
    accent: 'entre la France et l’Angola',
    after: '',
    statementA:
      'Nous développons des solutions de cybersécurité, réseau, ' +
      'systèmes informatiques, téléphonie VoIP et assistance technique. ' +
      'Nous travaillons à distance et',
    statementAccent: 'dans vos locaux',
    statementB: ', selon les disponibilités.',
    alt: 'Illustration d’un centre de données en verre bleu',
    cards: [
      {
        icon: 'award',
        title: 'Responsable technique',
        text: 'Technicien supérieur en systèmes et réseaux informatiques',
        place: 'France',
      },
      {
        icon: 'school',
        title: 'Université Agostinho Neto',
        text: 'Professionnels diplômés',
        place: 'Angola',
      },
      {
        icon: 'school',
        title: 'Université Indépendante d’Angola',
        text: 'Professionnels diplômés',
        place: 'Angola',
      },
      {
        icon: 'map',
        title: 'Collaborateurs sur place',
        text: 'Interventions dans les locaux de nos clients',
        place: 'Angola',
      },
    ],
  },
  stack: {
    before: 'Les',
    accent: 'technologies',
    after: 'que nous utilisons',
  },
  numbers: [
    { value: '2', label: 'Pays : France et Angola' },
    { value: '6', label: 'Domaines de service' },
    { value: '10', label: 'Technologies de référence' },
    { value: '100%', label: 'Projets chiffrés sur mesure' },
  ],
  presence: {
    before: 'Présents dans',
    accent: 'deux pays',
    after: '',
    text:
      'Nous intervenons à distance et dans les locaux de nos clients ' +
      'grâce à nos collaborateurs sur place, selon les disponibilités.',
    alt: 'Globe reliant la France et l’Angola',
    places: [
      {
        code: 'FR',
        name: 'France',
        role: 'Responsable technique · assistance à distance',
      },
      {
        code: 'AO',
        name: 'Angola',
        role: 'Collaborateurs sur place · interventions sur site',
      },
    ],
  },
  process: {
    before: 'Notre',
    accent: 'méthode',
    after: '',
    intro: 'Du premier contact au suivi, en quatre étapes.',
    steps: [
      {
        icon: 'message',
        title: 'Contact',
        text: 'Écrivez-nous sur WhatsApp ou par e-mail et décrivez votre besoin.',
      },
      {
        icon: 'file',
        title: 'Devis',
        text: 'Nous étudions votre cas et vous envoyons une offre sur mesure.',
      },
      {
        icon: 'wrench',
        title: 'Mise en place',
        text: 'Installation à distance ou dans vos locaux, avec l’équipe sur place.',
      },
      {
        icon: 'headset',
        title: 'Suivi',
        text: 'Supervision et assistance technique après la livraison.',
      },
    ],
  },
  audience: {
    before: 'Des solutions pensées',
    accent: 'pour vous.',
    after: '',
    prev: 'Précédent',
    goto: 'Aller à la diapositive',
    next: 'Suivant',
    items: [
      {
        icon: 'school',
        title: 'Centres de formation',
        lead: 'Des labs prêts pour former et tester.',
        text:
          'Labs cybersécurité, environnements virtualisés et accès ' +
          'distant pour les étudiants et formateurs.',
      },
      {
        icon: 'building',
        title: 'TPE et micro-entreprises',
        lead: 'L’informatique d’un grand groupe, à votre échelle.',
        text:
          'Téléphonie VoIP, supervision Zabbix et infrastructure ' +
          'informatique adaptée aux petites entreprises.',
      },
      {
        icon: 'briefcase',
        title: 'Professionnels indépendants',
        lead: 'Plus de temps pour l’essentiel.',
        text:
          'Agents IA, automatisation et solutions informatiques ' +
          'personnalisées pour développer votre activité.',
      },
    ],
  },
  work: {
    label: 'Projet phare',
    name: 'Doutor Livre',
    before: 'Consulter un médecin',
    accent: 'sans file d’attente',
    after: ', partout en Angola.',
    text:
      'Nous avons développé Doutor Livre, une plateforme de prise de ' +
      'rendez-vous et de téléconsultation : le patient trouve un ' +
      'professionnel de santé, réserve et le consulte en vidéo ; le ' +
      'médecin gère son agenda, ses notes et ses ordonnances.',
    points: [
      'Android, iOS et web',
      'Téléconsultation avec chat',
      'Ordonnances et notes cliniques',
    ],
    altHome: 'Écran d’accueil de l’application Doutor Livre',
    altCall: 'Téléconsultation dans l’application Doutor Livre',
  },
  demos: {
    before: 'Découvrez nos solutions',
    accent: 'en action',
    after: '',
    text:
      'Demandez une démonstration personnalisée de nos solutions VoIP, ' +
      'cybersécurité et agents IA.',
    cta: 'Demander une démonstration',
    onRequest: 'Démonstration sur demande',
    onRequestText:
      'Nous présentons cette solution lors d’une session à distance, ' +
      'adaptée à votre cas.',
    items: [
      { id: 'voip', icon: 'phone', title: 'Téléphonie IP / Issabel' },
      { id: 'security', icon: 'shield', title: 'Cybersécurité' },
      { id: 'monitoring', icon: 'activity', title: 'Supervision' },
      { id: 'infra', icon: 'server', title: 'Infrastructure et data center' },
      { id: 'ai', icon: 'bot', title: 'Agents IA' },
    ],
    videoTitle: 'Démonstration : téléphonie IP avec Issabel',
  },
  faq: {
    before: 'Questions',
    accent: 'fréquentes',
    after: '',
    text: 'Vous ne trouvez pas la réponse ? Écrivez-nous, nous répondons vite.',
    items: [
      {
        q: 'Travaillez-vous uniquement en Angola ?',
        a:
          'Non. Nous sommes présents en France et en Angola, et nous ' +
          'intervenons à distance pour les entreprises des deux pays.',
      },
      {
        q: 'Intervenez-vous dans les locaux du client ?',
        a:
          'Oui. En Angola, nos collaborateurs sur place interviennent ' +
          'dans vos locaux, selon les disponibilités.',
      },
      {
        q: 'Combien coûte un projet ?',
        a:
          'Chaque projet fait l’objet d’un devis. Décrivez votre besoin ' +
          'sur WhatsApp ou par e-mail et nous vous envoyons une offre.',
      },
      {
        q: 'Puis-je voir une démonstration avant de décider ?',
        a:
          'Oui. Nous présentons nos solutions VoIP, cybersécurité et ' +
          'agents IA lors d’une session à distance, et la vidéo de la ' +
          'téléphonie IP avec Issabel est déjà disponible.',
      },
      {
        q: 'À qui s’adressent vos solutions ?',
        a:
          'Aux centres de formation, TPE et micro-entreprises et aux ' +
          'professionnels indépendants qui ont besoin d’une ' +
          'informatique fiable.',
      },
      {
        q: 'Avec quelles technologies travaillez-vous ?',
        a:
          'Issabel, Zabbix, Grafana, Centreon, Wazuh, pfSense, Kali ' +
          'Linux, Windows Server, Claude Code et OpenFlow, entre autres.',
      },
    ],
  },
  cta: {
    before: 'Envie de savoir comment notre technologie peut',
    accent: 'aider',
    after: 'votre entreprise ?',
    whatsapp: 'Écrire sur WhatsApp',
    email: 'Envoyer un e-mail',
    hello: 'Bonjour, je souhaite obtenir un devis.',
    subject: 'Demande de devis',
  },
  footer: {
    company: 'Entreprise',
    services: 'Services',
    france: 'France',
    angola: 'Angola',
    slogan: 'Solutions professionnelles pour PME en France et en Angola.',
    rights: 'Tous droits réservés',
    language: 'Langue',
  },
};
