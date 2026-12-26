// Rótulo de licencia del visor en el idioma de la página. El dato
// (`license` en data/cases) está en español; el sitio es inglés-primario,
// así que la ruta EN lo traduce aquí. Un rótulo sin traducción conocida
// se muestra tal cual (las CC ya son iguales en los dos idiomas).
const EN: Record<string, string> = {
  "© de sus autores": "© their authors",
  "Dominio público": "Public domain",
  "Dominio público · obra del Gobierno de EE. UU.": "Public domain · US Government work",
  "Dominio público · obra del Gobierno de EE. UU. (17 USC §105)": "Public domain · US Government work (17 USC §105)",
  "Dominio público · NASA, obra del Gobierno de EE. UU.": "Public domain · NASA, US Government work",
  "Dominio público (NASA)": "Public domain (NASA)",
  "Uso libre con crédito «SOHO (ESA & NASA)»": "Free to use with credit \"SOHO (ESA & NASA)\"",
  "Dominio público (obra del Gobierno de Australia anterior a 1975)": "Public domain (Australian Government work before 1975)",
  "Registro público del Congreso de EE.UU. (testimonio escrito publicado por el Comité de Supervisión de la Cámara)":
    "US Congressional public record (written testimony published by the House Oversight Committee)",
  "Registro público del Congreso de EE.UU. (declaración publicada por el Comité de Supervisión de la Cámara)":
    "US Congressional public record (statement published by the House Oversight Committee)",
  "Intervenciones públicas en el Parlamento, de uso libre (Ley de Derecho de Autor de Japón, art. 40)":
    "Public statements in Parliament, free to use (Japanese Copyright Act, art. 40)",
  "Dominio público · obra anterior a 1928": "Public domain · work published before 1928",
  "Dominio público (captura de la transmisión oficial de la Cámara de Representantes de EE.UU.)":
    "Public domain (capture of the official US House of Representatives broadcast)",
  "Documento oficial público (Arquivo Nacional; Lei 9.610, art. 8.º, IV)":
    "Public official document (Arquivo Nacional; Law 9.610, art. 8, IV)",
  "Acto oficial de la administración pública italiana, excluido del derecho de autor (Ley 633/1941, art. 5)":
    "Official act of the Italian public administration, excluded from copyright (Law 633/1941, art. 5)",
  "Transcripción literal con fines documentales; derechos del contenido de sus autores":
    "Verbatim transcript for documentary purposes; content rights belong to its authors",
  "Formulario operativo sin originalidad protegible; reproducción fotográfica de terceros; nombres del personal tapados":
    "Operational form without protectable originality; third-party photographic reproduction; staff names covered",
  "Dominio público · publicado en 1909": "Public domain · published in 1909",
  "Dominio público · obra del Congreso de EE.UU. (PD-USGov-Congress)": "Public domain · US Congress work (PD-USGov-Congress)",
  "Dominio público · obra de 1942, sin renovación de copyright": "Public domain · 1942 work, copyright not renewed",
  "Dominio público · despacho de agencia sin firma publicado en 1934 (más de 70 años)":
    "Public domain · unsigned wire dispatch published in 1934 (over 70 years)",
  "Dominio público · artículo de prensa sin firma publicado en 1954 (más de 70 años)":
    "Public domain · unsigned press article published in 1954 (over 70 years)",
  "Dominio público (fotografías publicadas en 1952; Ley 9.610, art. 44, protección de 70 años)":
    "Public domain (photographs published in 1952; Law 9.610, art. 44, 70-year protection)",
  "Dominio público (foto sueca de 1946, por antigüedad)": "Public domain (Swedish photo from 1946, by age)",
  "Dominio público (PD-USGov-POTUS)": "Public domain (PD-USGov-POTUS)",
  "Dominio público (CC0)": "Public domain (CC0)",
  "Dominio público en EE.UU. (PD-US)": "Public domain in the US (PD-US)",
  "Dominio público (gobierno de EE. UU.)": "Public domain (US Government)",
  "Dominio público en EE. UU. (publicada entre 1931 y 1963 sin renovar el copyright)":
    "Public domain in the US (published between 1931 and 1963 without copyright renewal)",
  "Dominio público (Public Domain Mark 1.0)": "Public domain (Public Domain Mark 1.0)",
  "Open Government Licence v3.0 (Crown copyright, Ministerio de Defensa)": "Open Government Licence v3.0 (Crown copyright, Ministry of Defence)",
  "Dominio público (obra del gobierno de EE. UU., 17 U.S.C. § 105)": "Public domain (US Government work, 17 U.S.C. § 105)",
  "Dominio público (PD-USGov, obra de la Marina de EE. UU.)": "Public domain (PD-USGov, US Navy work)",
  "CC BY 4.0 · Fuente: Biblioteca Central del Ejército del Aire": "CC BY 4.0 · Source: Biblioteca Central del Ejército del Aire",
  "Dominio público (obra del Gobierno de EE. UU.)": "Public domain (US Government work)",
  "Open Parliament Licence v3.0": "Open Parliament Licence v3.0",
  "Publicado por el Departamento de Guerra (PURSUE Release 07) · obra de MUFON, organización privada: dominio público no garantizado":
    "Published by the Department of War (PURSUE Release 07) · work by MUFON, a private organization: public domain not guaranteed",
  "Publicado por el Departamento de Guerra (PURSUE Release 07) · obra de Documatica Research, contratista privado: dominio público no garantizado":
    "Published by the Department of War (PURSUE Release 07) · work by Documatica Research, a private contractor: public domain not guaranteed",
  "Publicado por el Departamento de Guerra (PURSUE Release 07) · informe de un contratista (BAASS): la exención del 17 USC §105 para obras del Gobierno no está garantizada":
    "Published by the Department of War (PURSUE Release 07) · contractor report (BAASS): the 17 USC §105 exemption for Government works is not guaranteed",
  "Publicado por el Departamento de Guerra (PURSUE Release 08) · informe de un contratista (BAASS): la exención del 17 USC §105 para obras del Gobierno no está garantizada":
    "Published by the Department of War (PURSUE Release 08) · contractor report (BAASS): the 17 USC §105 exemption for Government works is not guaranteed",
  "Dominio público (1883)": "Public domain (1883)",
  "Dominio público · publicado en 1897": "Public domain · published in 1897",
  "Dominio público · publicado en 1904": "Public domain · published in 1904",
  "Dominio público · publicado en 1913": "Public domain · published in 1913",
  "Dominio público · registro del Gobierno de EE. UU. de 1904": "Public domain · 1904 US Government record",
  "Dominio público · obra del Gobierno de EE. UU. (según Commons)": "Public domain · US Government work (per Commons)",
  "Dominio público (copyright no renovado, publicado en EE. UU. en 1947)":
    "Public domain (copyright not renewed, published in the US in 1947)",
  "Obra del Gobierno de EE. UU., dominio público (17 USC §105)": "US Government work, public domain (17 USC §105)",
  "Informe oficial publicado por el SEFAA; el sitio no declara licencia, se reproduce con crédito a la fuente":
    "Official report published by SEFAA; the site states no license, reproduced with credit to the source",
  "© los autores (2008); no se reproduce": "© the authors (2008); not reproduced",
  "© Sara Jane Osborn": "© Sara Jane Osborn",
  "Dominio público (foto portuguesa anterior a 1970; publicada en 1917)":
    "Public domain (Portuguese photo from before 1970; published in 1917)",
  "Crown copyright (Nueva Zelanda) · publicado por la Fuerza de Defensa de Nueva Zelanda en 2010 bajo la Ley de Información Oficial; Internet Archive lo marca como dominio público":
    "Crown copyright (New Zealand) · released by the New Zealand Defence Force in 2010 under the Official Information Act; Internet Archive marks it as public domain",
  "© Secretaría de Prensa de la Presidencia de El Salvador": "© Press Office of the Presidency of El Salvador",
  "© Universidad de Curtin": "© Curtin University",
  "Dominio público en Australia · documento del Commonwealth de 1972 cuyo copyright venció a los 50 años de hacerse (Copyright Act 1968, reforma vigente desde 2019)":
    "Public domain in Australia · 1972 Commonwealth document whose copyright expired 50 years after it was made (Copyright Act 1968, as amended from 2019)",
};

export function licenseLabel(license: string | undefined, locale: "es" | "en"): string | undefined {
  if (!license || locale === "es") return license;
  return EN[license] ?? license;
}
