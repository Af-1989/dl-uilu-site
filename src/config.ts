// Contactos da empresa, iguais em todas as linguas.
export const contacts = {
  email: 'comercial@dluilu.com',
  france: ['+33 7 51 40 04 96', '+33 6 95 28 68 89'],
  angola: ['+244 949 931 565', '+244 931 497 620'],
};

/** Numero so com digitos, para links wa.me e tel:. */
export const digits = (phone: string) => phone.replace(/\D/g, '');

/** Numero de WhatsApp que recebe os pedidos do formulario, por lingua. */
export const formWhatsapp = {
  pt: digits(contacts.angola[0]),
  fr: digits(contacts.france[0]),
} as const;

export const stack = [
  'Issabel',
  'Zabbix',
  'Grafana',
  'Centreon',
  'Wazuh',
  'pfSense',
  'Kali Linux',
  'Windows Server',
  'Claude Code',
  'OpenFlow',
];
