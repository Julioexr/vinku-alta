# Instrucciones de revisión · Vinku

Repositorio PÚBLICO de Vinku: formulario de alta (`index.html`, GitHub Pages), material de captación en PDF (`material/`), kit e imágenes de redes (`social/`) e iconos del panel. Todo lo que entra aquí lo puede ver cualquiera.

Muchos cambios los sube Claude directamente a `main` sin revisión humana. Revisa cada cambio contra estas normas, además de buscar errores normales. Escribe los hallazgos en español.

## Qué es «Important» en este repositorio

Reserva Important para lo que rompe algo, filtra datos o incumple una norma fija de Vinku:

- Rompe la app publicada, el acceso o un flujo que usan clientes reales (formulario de alta con `?t=`, PDF enlazados desde el backoffice y desde Metricool).
- Filtra datos: un negocio puede ver datos de otro, una consulta o RPC sin limitar por negocio donde RLS no lo cubre, o un código público (enlace de cita, cocina, tablet de fichaje) mostrado fuera de su página.
- Mete un secreto en el código: claves de API, tokens, la service role key, contraseñas o claves de Resend, Meta, Telegram o Anthropic. En el navegador solo puede ir la clave publishable de Supabase.
- Apunta a un proyecto de Supabase que no sea `dropavwogusvklzkxnhz`.
- Incumple en texto visible cualquiera de las normas de texto y marca de abajo.

Estilo, nombres y refactorizaciones son, como mucho, Nit.

## Normas de texto y marca (Important si aparecen en texto visible)

- Nunca «Hablas siempre con Julio», «hablas conmigo» ni ninguna promesa de que siempre atiende una persona: Vinku vende asistentes de IA y de voz. Lo correcto: «Te lo dejamos funcionando», «Soporte por WhatsApp en 24 h laborables».
- Nunca «compatible con tu TPV» ni «se conecta con tu TPV». Lo correcto: «Funciona con la caja que ya tienes: no tienes que cambiar tu TPV» o «si tu TPV lo permite, lo conectamos».
- Nunca «para los 5 primeros clientes» ni plazas limitadas en ofertas de lanzamiento.
- Nunca «Castellón» ni «negocios locales» en textos comerciales de Vinku (sí vale en direcciones o datos de los negocios de demo).
- Un parte de trabajo, presupuesto u orden de reparación nunca se llama «factura», y nada en las apps de clientes emite tiques ni facturas (Verifactu).
- Nada de testimonios, clientes ni cifras de resultados inventados. Las maquetas con datos de muestra llevan «Datos de ejemplo».
- Logo: solo el v2 (dos eslabones que forman una V, terracota y azul mar). Cualquier SVG o imagen del logo antiguo de dos anillos es Important.
- El NIF, el domicilio y los datos personales de Julio solo pueden aparecer en el Aviso legal.
- Nada envía mensajes (WhatsApp, correo, SMS) a un prospecto de forma automática ni sin su permiso registrado (LSSI): como mucho se abre la app de correo o WhatsApp con el texto escrito para que Julio lo envíe.
- Textos en español de España.

## Comprueba siempre

- Al ser público, cualquier secreto, token, dato de un cliente real (nombre, teléfono, email, NIF, respuestas del formulario) o enlace con token es Important.
- No se borra ni se renombra un PDF o una imagen ya publicada en `material/` o `social/`: los enlaces del backoffice y de las publicaciones programadas dejarían de funcionar (Important).
- Las imágenes de redes usan el logo v2 y las frases aprobadas; nada de testimonios ni clientes inventados, y el contenido hecho con IA lo dice cuando toca.
- `supabase/functions/` es una copia de referencia: si cambia, comprueba que no amplía `INTAKE_ORIGINS` a dominios ajenos.

## No reportes

- Lo que ya comprueban TypeScript, el linter o el formateador.
- Los PDF e imágenes binarias en sí (revisa sus nombres y dónde se enlazan, no su contenido).
- `material/_src/` salvo que cambie el logo o los textos.

## Límite de Nits

Como mucho 5 Nits por revisión. Las afirmaciones sobre cómo se comporta algo necesitan una cita `archivo:línea`, no una suposición por el nombre.
