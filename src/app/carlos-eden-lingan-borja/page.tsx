import type { Metadata } from "next";
import Link from "next/link";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import Breadcrumbs from "@/components/Breadcrumbs";
import { SITE_NAME, SITE_URL } from "@/lib/utils";

const PAGE_URL = `${SITE_URL}/carlos-eden-lingan-borja/`;

export const metadata: Metadata = {
  title: "Carlos Eden Lingan Borja (Charlie Lingan) — Propietario de Equipaje Ordenado",
  description:
    "Conoce a Carlos Eden Lingan Borja, más conocido como Charlie Lingan, fundador, titular legal y responsable editorial de equipajeordenado.com y sus guías de maletas y cubos organizadores.",
  alternates: {
    canonical: PAGE_URL,
  },
  openGraph: {
    type: "profile",
    locale: "es_ES",
    url: PAGE_URL,
    siteName: SITE_NAME,
    title: "Carlos Eden Lingan Borja (Charlie Lingan) — Equipaje Ordenado",
    description:
      "Información oficial sobre la titularidad, propósito editorial y trayectoria empresarial de Carlos Eden Lingan Borja al frente de equipajeordenado.com.",
  },
};

const profileSchema = {
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  url: PAGE_URL,
  name: "Carlos Eden Lingan Borja (Charlie Lingan) — Titular de Equipaje Ordenado",
  inLanguage: "es",
  mainEntity: {
    "@type": "Person",
    name: "Carlos Eden Lingan Borja",
    alternateName: "Charlie Lingan",
    email: "info@charlielingan.com",
    url: "https://charlielingan.com",
    sameAs: ["https://charlielingan.com"],
    jobTitle: "Fundador, propietario legal y director editorial de Equipaje Ordenado",
    worksFor: {
      "@type": "Organization",
      name: SITE_NAME,
      url: SITE_URL,
    },
    knowsAbout: [
      "Maletas de cabina",
      "Cubos organizadores de equipaje",
      "Medidas de equipaje de mano por aerolínea",
      "Planificación inteligente de viajes",
    ],
  },
};

export default function CarlosEdenLinganBorjaPage() {
  const breadcrumbItems = [
    { label: "Inicio", href: "/" },
    { label: "Carlos Eden Lingan Borja" },
  ];

  return (
    <>
      <Header />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(profileSchema) }}
      />

      <main className="min-h-screen bg-light-bg/60 pb-20">
        {/* Editorial Hero Header (Variant 2) */}
        <section className="hero border-b border-primary-dark/40 py-14 sm:py-16">
          <div className="hero-grid" aria-hidden="true" />
          <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 relative z-10">
            <div className="mb-5 [&_a]:text-sky-300 [&_a:hover]:text-white [&_li]:text-sky-100/80 [&_span]:text-white">
              <Breadcrumbs items={breadcrumbItems} />
            </div>

            <div className="max-w-3xl">
              <span className="inline-flex items-center gap-2 rounded-full border border-sky-400/35 bg-white/10 px-3.5 py-1 text-xs font-bold uppercase tracking-wider text-amber-300">
                Transparencia Editorial · equipajeordenado.com
              </span>
              <h1 className="mt-4 text-3xl sm:text-4xl lg:text-5xl font-extrabold tracking-tight text-white leading-tight">
                CARLOS EDEN LINGAN BORJA
              </h1>
              <p className="mt-3 text-base sm:text-lg text-sky-100/90 leading-relaxed">
                Más conocido como <strong className="text-white">Charlie Lingan</strong>,
                fundador, titular legal y responsable editorial de{" "}
                <strong className="text-white">equipajeordenado.com</strong>.
              </p>
            </div>
          </div>
        </section>

        {/* Main 2-Column Layout (Variant 2: Sidebar Left + Editorial Content Right) */}
        <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 -mt-6 relative z-20">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
            {/* Left Sidebar: Credentials & Direct Contact */}
            <aside className="lg:col-span-4 space-y-6">
              {/* Business Trajectory Card */}
              <section className="rounded-3xl border border-border-light bg-white p-6 shadow-sm">
                <span className="eyebrow">Respaldo empresarial</span>
                <h2 className="mt-3 text-xl font-extrabold text-primary-dark leading-snug">
                  Trayectoria empresarial que respalda a equipajeordenado.com
                </h2>
                <p className="mt-3 text-sm leading-relaxed text-brand-gray">
                  Detrás de cada tabla de medidas de cabina y comparativa de
                  organizadores publicada en equipajeordenado.com existe una
                  gestión digital consolidada. Charlie Lingan es emprendedor
                  digital y constructor de marcas propias con experiencia directa
                  en operaciones, comercio electrónico y calidad de servicio.
                </p>

                <div className="mt-5 space-y-3">
                  <div className="rounded-2xl border border-blue-100 bg-light-bg p-4">
                    <p className="text-sm font-extrabold text-primary-dark">
                      You Minox
                    </p>
                    <p className="mt-1 text-xs leading-relaxed text-brand-gray">
                      Marca especializada de comercio electrónico enfocada en
                      calidad de formulación, logística directa al cliente y
                      expansión digital.
                    </p>
                  </div>
                  <div className="rounded-2xl border border-blue-100 bg-light-bg p-4">
                    <p className="text-sm font-extrabold text-primary-dark">
                      Venzzio
                    </p>
                    <p className="mt-1 text-xs leading-relaxed text-brand-gray">
                      Firma de accesorios y gafas polarizadas construida con
                      foco en diseño funcional, control de materiales y venta
                      online.
                    </p>
                  </div>
                  <div className="rounded-2xl border border-blue-100 bg-light-bg p-4">
                    <p className="text-sm font-extrabold text-primary-dark">
                      Proflimsa
                    </p>
                    <p className="mt-1 text-xs leading-relaxed text-brand-gray">
                      Empresa consolidada de servicios corporativos e
                      industriales con décadas de operación continua y procesos
                      certificados.
                    </p>
                  </div>
                </div>
              </section>

              {/* Direct Contact Card */}
              <section className="rounded-3xl border border-primary/20 bg-gradient-to-br from-primary-dark to-[#022047] p-6 text-white shadow-md">
                <span className="inline-block rounded-full bg-amber-400/20 px-3 py-1 text-[11px] font-bold uppercase tracking-wider text-amber-300">
                  Canal oficial de equipajeordenado.com
                </span>
                <h2 className="mt-3 text-xl font-extrabold text-white leading-snug">
                  Contacto directo para consultas y correcciones sobre medidas de equipaje
                </h2>
                <p className="mt-3 text-sm leading-relaxed text-sky-100/90">
                  Si detectas un cambio reciente en la política de cabina de
                  alguna aerolínea, deseas sugerir una comparativa de cubos de
                  compresión o plantear una consulta editorial o comercial sobre
                  equipajeordenado.com, puedes escribir directamente al titular:
                </p>
                <div className="mt-5">
                  <a
                    href="mailto:info@charlielingan.com"
                    className="inline-flex w-full items-center justify-center gap-2 rounded-2xl bg-amber-400 px-4 py-3 text-sm font-extrabold text-slate-950 shadow-sm transition hover:bg-amber-300"
                  >
                    <span>✉</span>
                    <span>info@charlielingan.com</span>
                  </a>
                </div>
                <p className="mt-3 text-xs text-sky-200/80">
                  Atención directa para lectores, correcciones verificables y
                  solicitudes legales del portal.
                </p>
              </section>
            </aside>

            {/* Right Main Column: Owner Identity, Niche Purpose, Official Site */}
            <div className="lg:col-span-8 space-y-6">
              {/* Section 1: Owner Identity & Compliance */}
              <section className="rounded-3xl border border-border-light bg-white p-7 sm:p-9 shadow-sm">
                <span className="eyebrow">Identidad y cumplimiento</span>
                <h2 className="mt-3 text-2xl sm:text-3xl font-extrabold text-brand-black tracking-tight">
                  Titularidad legal y dirección editorial de Equipaje Ordenado
                </h2>
                <div className="mt-4 space-y-4 text-base leading-relaxed text-brand-gray">
                  <p>
                    El dominio <strong>equipajeordenado.com</strong> es propiedad
                    exclusiva de <strong>CARLOS EDEN LINGAN BORJA</strong>, más conocido
                    profesionalmente como <strong>Charlie Lingan</strong>, quien
                    ejerce como fundador, titular legal y director editorial de
                    todo el contenido publicado en esta plataforma.
                  </p>
                  <p>
                    Esta página de identificación existe para ofrecer claridad
                    absoluta a cada viajero, colaborador y plataforma tecnológica
                    sobre quién respalda las guías de maletas y equipaje de mano
                    del sitio. La operación de equipajeordenado.com sigue los
                    criterios de transparencia exigidos por{" "}
                    <strong>Google AdSense</strong>, el{" "}
                    <strong>Acuerdo Operativo de Amazon Afiliados</strong> y los
                    estándares de calidad, experiencia y confiabilidad{" "}
                    <strong>E-E-A-T de Google</strong>.
                  </p>
                  <p>
                    Todo artículo, tabla comparativa o recomendación de compra se
                    publica bajo criterio editorial independiente. Cuando un
                    enlace dirigido a Amazon genera una comisión por compra
                    adscrita, se informa con claridad en nuestro{" "}
                    <Link
                      href="/aviso-legal/"
                      className="font-semibold text-primary underline underline-offset-4 hover:text-primary-dark"
                    >
                      Aviso Legal
                    </Link>{" "}
                    sin añadir ningún coste adicional al precio que paga el
                    lector.
                  </p>
                </div>

                <div className="mt-6 grid grid-cols-1 sm:grid-cols-3 gap-3">
                  <div className="rounded-2xl border border-border-light bg-light-bg/70 p-4">
                    <p className="text-[11px] font-bold uppercase tracking-wider text-primary">
                      Titular legal
                    </p>
                    <p className="mt-1 text-sm font-bold text-brand-black">
                      CARLOS EDEN LINGAN BORJA
                    </p>
                  </div>
                  <div className="rounded-2xl border border-border-light bg-light-bg/70 p-4">
                    <p className="text-[11px] font-bold uppercase tracking-wider text-primary">
                      Nombre público
                    </p>
                    <p className="mt-1 text-sm font-bold text-brand-black">
                      Charlie Lingan
                    </p>
                  </div>
                  <div className="rounded-2xl border border-border-light bg-light-bg/70 p-4">
                    <p className="text-[11px] font-bold uppercase tracking-wider text-primary">
                      Correo oficial
                    </p>
                    <p className="mt-1 text-sm font-bold text-brand-black break-all">
                      info@charlielingan.com
                    </p>
                  </div>
                </div>
              </section>

              {/* Section 2: Real Niche Purpose */}
              <section className="rounded-3xl border border-border-light bg-white p-7 sm:p-9 shadow-sm">
                <span className="eyebrow">Propósito del proyecto</span>
                <h2 className="mt-3 text-2xl sm:text-3xl font-extrabold text-brand-black tracking-tight">
                  Por qué nació Equipaje Ordenado para planificar maletas y cubos de viaje
                </h2>
                <div className="mt-4 space-y-4 text-base leading-relaxed text-brand-gray">
                  <p>
                    Preparar una maleta de cabina suele convertirse en una fuente
                    innecesaria de estrés cuando cada aerolínea aplica límites
                    distintos en centímetros, kilos y artículos personales.{" "}
                    <strong>equipajeordenado.com</strong> fue creado para resolver
                    ese problema concreto reuniendo guías claras sobre maletas de
                    cabina, cubos organizadores de equipaje y planificación
                    inteligente de viajes en un solo lugar.
                  </p>
                  <p>
                    En lugar de fichas genéricas, el portal contrasta dimensiones
                    de cabina, materiales de carcasa rígida frente a tela
                    balística, sistemas de compresión mediante cubos y normas de
                    seguridad para líquidos y baterías. El objetivo práctico es
                    que cualquier pasajero pueda elegir su equipaje con datos
                    verificados, aprovechar cada litro interior y evitar recargos
                    de última hora en la puerta de embarque.
                  </p>
                  <p>
                    Desde la{" "}
                    <Link
                      href="/medidas-equipaje-de-mano/"
                      className="font-semibold text-primary underline underline-offset-4 hover:text-primary-dark"
                    >
                      tabla de medidas por aerolínea
                    </Link>{" "}
                    hasta nuestra{" "}
                    <Link
                      href="/equipaje-de-mano/"
                      className="font-semibold text-primary underline underline-offset-4 hover:text-primary-dark"
                    >
                      guía completa de equipaje de mano
                    </Link>
                    , cada recurso prioriza ahorrar tiempo al empacar y evitar
                    compras duplicadas o maletas que no encajan en el medidor del
                    aeropuerto.
                  </p>
                </div>
              </section>

              {/* Section 3: Single External Dofollow Link to charlielingan.com */}
              <section className="rounded-3xl border border-blue-200 bg-gradient-to-r from-light-bg via-white to-amber-50/40 p-7 sm:p-9 shadow-sm">
                <span className="eyebrow">Referencia oficial del fundador</span>
                <h2 className="mt-3 text-2xl font-extrabold text-primary-dark tracking-tight">
                  Sitio personal del fundador de Equipaje Ordenado
                </h2>
                <p className="mt-3 text-base leading-relaxed text-brand-gray">
                  Quienes deseen profundizar en la trayectoria empresarial,
                  proyectos editoriales y visión digital de{" "}
                  <strong>CARLOS EDEN LINGAN BORJA</strong> más allá del ámbito de las
                  maletas de cabina y la organización de viajes pueden consultar
                  directamente{" "}
                  <a
                    href="https://charlielingan.com"
                    target="_blank"
                    rel="noopener"
                    className="font-bold text-primary underline decoration-2 underline-offset-4 hover:text-primary-dark"
                  >
                    charlielingan.com
                  </a>
                  , donde se centraliza su perfil profesional actualizado.
                </p>
                <div className="mt-5 flex flex-wrap gap-3 text-xs font-semibold text-brand-gray">
                  <Link
                    href="/politica-privacidad/"
                    className="rounded-full border border-border-light bg-white px-3.5 py-1.5 hover:border-primary hover:text-primary transition-colors"
                  >
                    Política de Privacidad
                  </Link>
                  <Link
                    href="/politica-de-cookies/"
                    className="rounded-full border border-border-light bg-white px-3.5 py-1.5 hover:border-primary hover:text-primary transition-colors"
                  >
                    Política de Cookies
                  </Link>
                  <Link
                    href="/aviso-legal/"
                    className="rounded-full border border-border-light bg-white px-3.5 py-1.5 hover:border-primary hover:text-primary transition-colors"
                  >
                    Aviso Legal
                  </Link>
                </div>
              </section>
            </div>
          </div>
        </div>
      </main>

      <Footer />
    </>
  );
}
