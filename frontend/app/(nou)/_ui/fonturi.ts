import { Bricolage_Grotesque } from "next/font/google";

/**
 * Fonturile noului site (25.11.2026, masurate pe 28.11).
 *
 * Un singur font descarcat: Bricolage Grotesque 800, pentru titluri (identitatea paginii), cu `latin-ext` (ă, ș, ț
 * sunt in afara setului `latin`). Textul si bonul folosesc fonturile SISTEMULUI (nou.css: --f-text, --f-mono).
 *
 * De ce, masurat (telefon, procesor incetinit de 4 ori, rulari intercalate fata de main): fiecare fisier de font
 * incarcat la pornire costa timp pe firul principal, chiar daca textul nu-l foloseste inca. Cu Geist pentru text si
 * Geist Mono pentru bon (7 fisiere), prima pictura venea cu 40-80 ms mai tarziu decat pe vechiul site; vechiul site
 * scria tot textul in Arial si incarca doar doua fisiere. Cu toate fisierele blocate, pagina noua ajungea la nivelul
 * vechiului site; deci de aici venea diferenta, nu din CSS (mastile, umbrele, text-wrap au fost verificate pe rand).
 */
export const afisaj = Bricolage_Grotesque({
  subsets: ["latin", "latin-ext"],
  weight: ["800"],
  variable: "--font-afisaj",
  display: "swap",
});

export const clasaFonturi = afisaj.variable;
