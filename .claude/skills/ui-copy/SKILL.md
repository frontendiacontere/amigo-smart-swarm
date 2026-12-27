---
name: ui-copy
description: How AmigoSmart writes screens and emails in Spanish and English. Use when writing or reviewing any text a professional or customer reads.
---

# Copy in AmigoSmart

Spanish is the default, so write it first. Then write the English for the same purpose. Neither is a
translation of the other word by word.

## Voice

- Short, plain and calm. Say what happened and what to do next.
- Spanish: neutral Latin American, with **tú**. Never mix it with usted.
- Do not assume anyone's gender. Prefer "Te damos la bienvenida" to "Bienvenido".
- Use the words in `docs/GLOSSARY.md`, the same one every time, in both languages.
- No jokes in errors. No exclamation marks, except when a booking is confirmed.

## Patterns

| Where | Spanish | English |
| --- | --- | --- |
| Button: a verb and its object | Solicitar horario | Request time |
| Loading | Buscando horarios… | Finding times… |
| Empty: what goes here, and how to start | Aún no tienes servicios. Agrega el primero. | You have no services yet. Add your first one. |
| Error: what failed, then the way out | No pudimos guardar los cambios. Inténtalo de nuevo. | We couldn't save your changes. Try again. |
| Field error: how to fix it | Escribe un correo válido, como ana@ejemplo.com | Enter a valid email, like ana@example.com |
| Sentence case for titles and buttons | Tu próxima cita | Your next appointment |

## Never promise more than the product does

| Topic | Say | Not |
| --- | --- | --- |
| Requesting | Solicitud enviada. Te avisaremos cuando la confirmen. | Cita reservada |
| Drive time | unos 20 minutos, estimado | 20 minutos |
| Unknown | No pudimos calcular el trayecto | 0 minutos |
| No times | No hay horarios para esta dirección. Prueba otro día. | Estamos demasiado lejos |
| Payment record | Pago registrado como Zelle | Pago recibido |

"No hay horarios" never gives a reason: it could reveal where the professional is.

## Emails

The subject says what happened. The first line says it again, with the service and time. One button. Leave
out the customer's address and phone number.

## Mechanics

- Whole sentences in the translation file, with named placeholders. Never join pieces in code.
- Plurals use the translation format, not "(s)".
- Dates, times and money come from the language's format.
- English and Spanish differ in length: check both at phone width.
- Text read aloud (button names, image descriptions) is translated too.

## Deliver

A table: key, Spanish, English, where it appears. Mark any word missing from the glossary.
