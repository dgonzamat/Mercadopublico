import { LocaleLink } from "@/components/LocaleLink";
import { decades } from "@/lib/decades";

/** Enlaces a las páginas por década (/cases/ y el pie de cada década). */
export function DecadeLinks({ current, locale }: { current?: string; locale: "es" | "en" }) {
  return (
    <div className="flex flex-wrap gap-2">
      {decades.map((d) => (
        <LocaleLink
          key={d.slug}
          href={`/cases/decade/${d.slug}`}
          aria-current={d.slug === current ? "page" : undefined}
          className={`inline-flex min-h-[44px] items-center border px-3 font-mono text-sm ${d.slug === current ? "border-text bg-text text-bg" : "border-border hover:border-text"}`}
        >
          {locale === "es" ? d.start : d.slug}
        </LocaleLink>
      ))}
    </div>
  );
}
