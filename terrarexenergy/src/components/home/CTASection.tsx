import { Link } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { Button } from "@/components/ui/button";
import { ArrowRight, Sun, Sparkles, CheckCircle2, Phone } from "lucide-react";

export function CTASection() {
  const { t } = useTranslation();

  const benefits = [
    t("cta.freeConsultation"),
    t("cta.noObligations"),
    t("cta.compareVendors"),
    t("cta.expertGuidance"),
  ];

  return (
    <section className="py-24 md:py-32 bg-background relative overflow-hidden">
      {/* Background Decoration */}
      <div className="absolute inset-0">
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] bg-gradient-to-r from-primary/10 to-accent/10 rounded-full blur-[150px]" />
      </div>

      <div className="container mx-auto px-4 relative z-10">
        <div className="max-w-4xl mx-auto">
          {/* Main Card */}
          <div className="relative p-10 md:p-16 rounded-[2.5rem] bg-gradient-to-br from-slate-900 via-blue-950 to-slate-900 border border-white/10 overflow-hidden">
            {/* Background Pattern */}
            <div className="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.02)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.02)_1px,transparent_1px)] bg-[size:40px_40px]" />
            <div className="absolute top-0 right-0 w-[400px] h-[400px] bg-cyan-500/10 rounded-full blur-[120px]" />
            <div className="absolute bottom-0 left-0 w-[300px] h-[300px] bg-blue-500/10 rounded-full blur-[100px]" />
            
            <div className="relative z-10 text-center">
              <div className="inline-flex items-center gap-2 px-5 py-2.5 rounded-full bg-cyan-500/10 border border-cyan-500/20 text-cyan-400 text-sm font-semibold mb-8">
                <Sparkles className="w-4 h-4" />
                {t("cta.badge")}
              </div>

              <h2 className="font-display text-3xl md:text-4xl lg:text-5xl font-bold text-white mb-6 leading-tight">
                {t("cta.title")}{" "}
                <span className="bg-gradient-to-r from-cyan-400 to-blue-400 bg-clip-text text-transparent">
                  {t("cta.titleHighlight")}
                </span>
              </h2>

              <p className="text-lg md:text-xl text-blue-100/70 mb-10 max-w-2xl mx-auto">
                {t("cta.subtitle")}
              </p>

              {/* CTA Buttons */}
              <div className="flex flex-col sm:flex-row items-center justify-center gap-4 mb-10">
                <Link to="/calculator">
                  <Button className="h-14 px-8 text-base font-semibold bg-gradient-to-r from-cyan-500 to-blue-500 hover:from-cyan-400 hover:to-blue-400 border-0 shadow-lg shadow-cyan-500/25 hover:shadow-cyan-400/40 transition-all duration-300 hover:scale-105">
                    <Sun className="w-5 h-5 mr-2" />
                    {t("cta.calculateSavings")}
                  </Button>
                </Link>
                <Link to="/vendors">
                  <Button variant="outline" className="h-14 px-8 text-base font-semibold bg-white/5 border-white/20 text-white hover:bg-white/10 hover:border-white/30">
                    {t("cta.browseVendors")}
                    <ArrowRight className="w-5 h-5 ml-2" />
                  </Button>
                </Link>
              </div>

              {/* Benefits */}
              <div className="flex flex-wrap items-center justify-center gap-x-6 gap-y-3">
                {benefits.map((benefit, index) => (
                  <div key={index} className="flex items-center gap-2 text-blue-200/70 text-sm">
                    <CheckCircle2 className="w-4 h-4 text-cyan-400" />
                    {benefit}
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Contact Bar */}
          <div className="mt-8 flex flex-col sm:flex-row items-center justify-center gap-4 text-muted-foreground">
            <span className="text-sm">{t("cta.needHelp")}</span>
            <a 
              href="tel:+919876543210" 
              className="flex items-center gap-2 text-primary font-semibold hover:underline"
            >
              <Phone className="w-4 h-4" />
              {t("cta.callUs")}: +91 98765 43210
            </a>
          </div>
        </div>
      </div>
    </section>
  );
}
