# Site DL UILU SERVICES

Site estatico em Astro, com portugues em `/pt/` e frances em `/fr/` (os
mesmos URLs do site antigo). A raiz `/` encaminha para a lingua do
navegador.

- `npm install` e `npm run dev` para desenvolver; `npm run build` gera `dist/`.
- Textos: `src/i18n/pt.ts` e `src/i18n/fr.ts` (o frances tem de ter as
  mesmas chaves). Contactos e tecnologias: `src/config.ts`.
- Pagina: `src/components/Landing.astro`; estilos: `src/styles/global.css`.
- Fonte Instrument Sans vem do npm e e servida pelo proprio site, sem
  pedidos a Google Fonts.
- Ilustracoes (cidade isometrica, ondas, fitas) sao SVG gerados por
  `python3 tools/illustrations.py` para `public/img/`.
- Sem formulario nem servidor: os botoes abrem o WhatsApp (Angola no PT,
  Franca no FR) ou o cliente de e-mail com a mensagem preenchida.
- `public/demo-telefonia-ip-issabel.mp4` e a demo Issabel do site antigo.
- `public/og.png` (imagem de partilha nas redes sociais, 1200x630) foi
  gerada a partir do hero; refazer se o titulo mudar.

## Ilustrações de interface

`python3 tools/mockups.py` gera em `src/assets/art/` os mockups das soluções (Issabel, lab de cibersegurança, supervisão, agentes IA) e o globo França-Angola. Entram inline na página, por isso usam a fonte do site; só têm texto técnico, igual em PT e FR. Se o globo mudar, actualizar as posições `.tag-1`/`.tag-2` no CSS com os valores que o script imprime.
