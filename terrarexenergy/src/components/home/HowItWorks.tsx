import { Calculator, Users, FileText, Wrench, ArrowRight, CheckCircle2 } from "lucide-react";
import { Link } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { Button } from "@/components/ui/button";

export function HowItWorks() {
  const { t } = useTranslation();

  const steps = [
    {
      step: "01",
      icon: Calculator,
      title: t("howItWorks.step1Title"),
      description: t("howItWorks.step1Desc"),
      features: t("howItWorks.step1Features", { returnObjects: true }) as string[],
      color: "from-blue-500 to-cyan-500",
    },
    {
      step: "02",
      icon: Users,
      title: t("howItWorks.step2Title"),
      description: t("howItWorks.step2Desc"),
      features: t("howItWorks.step2Features", { returnObjects: true }) as string[],
      color: "from-emerald-500 to-teal-500",
    },
    {
      step: "03",
      icon: FileText,
      title: t("howItWorks.step3Title"),
      description: t("howItWorks.step3Desc"),
      features: t("howItWorks.step3Features", { returnObjects: true }) as string[],
      color: "from-violet-500 to-purple-500",
    },
    {
      step: "04",
      icon: Wrench,
      title: t("howItWorks.step4Title"),
      description: t("howItWorks.step4Desc"),
      features: t("howItWorks.step4Features", { returnObjects: true }) as string[],
      color: "from-amber-500 to-orange-500",
    },
  ];

  return (
    <section className="py-24 md:py-32 bg-background relative overflow-hidden">
      {/* Background Elements */}
      <div className="absolute top-40 right-0 w-[500px] h-[500px] bg-primary/5 rounded-full blur-[150px]" />
      <div className="absolute bottom-0 left-0 w-[400px] h-[400px] bg-accent/5 rounded-full blur-[120px]" />
      
      <div className="container mx-auto px-4 relative z-10">
        <div className="text-center mb-16">
          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-primary/10 text-primary text-sm font-semibold mb-6">
            <CheckCircle2 className="w-4 h-4" />
            {t("howItWorks.badge")}
          </div>
          <h2 className="font-display text-3xl md:text-4xl lg:text-5xl font-bold text-foreground mb-5">
            {t("howItWorks.title")} <span className="text-gradient-blue">{t("howItWorks.titleHighlight")}</span>
          </h2>
          <p className="text-muted-foreground text-lg max-w-2xl mx-auto">
            {t("howItWorks.subtitle")}
          </p>
        </div>

        {/* Steps */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
          {steps.map((item, index) => (
            <div 
              key={index} 
              className="group relative"
            >
              {/* Connection Line */}
              {index < steps.length - 1 && (
                <div className="hidden lg:block absolute top-16 left-[calc(100%+12px)] w-[calc(100%-24px)] h-0.5">
                  <div className="w-full h-full bg-gradient-to-r from-border to-border/50" />
                  <ArrowRight className="absolute -right-2 -top-2 w-4 h-4 text-muted-foreground" />
                </div>
              )}
              
              <div className="relative p-6 rounded-3xl bg-card border border-border hover:border-primary/30 hover:shadow-card transition-all duration-500 h-full">
                {/* Step Number Badge */}
                <div className="absolute -top-3 -right-3 w-10 h-10 rounded-full bg-gradient-to-br from-primary to-accent flex items-center justify-center text-sm font-bold text-primary-foreground shadow-lg">
                  {item.step}
                </div>

                {/* Icon */}
                <div className={`w-16 h-16 rounded-2xl bg-gradient-to-br ${item.color} flex items-center justify-center mb-5 group-hover:scale-110 transition-transform duration-500 shadow-lg`}>
                  <item.icon className="w-8 h-8 text-white" />
                </div>

                {/* Content */}
                <h3 className="font-display text-xl font-bold text-foreground mb-3">
                  {item.title}
                </h3>
                <p className="text-muted-foreground text-sm leading-relaxed mb-4">
                  {item.description}
                </p>

                {/* Features */}
                <div className="flex flex-wrap gap-2">
                  {item.features.map((feature, i) => (
                    <span 
                      key={i}
                      className="px-3 py-1 rounded-full bg-secondary text-secondary-foreground text-xs font-medium"
                    >
                      {feature}
                    </span>
                  ))}
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* CTA */}
        <div className="text-center">
          <Link to="/calculator">
            <Button className="h-12 px-8 bg-gradient-to-r from-primary to-accent hover:opacity-90 shadow-lg">
              {t("howItWorks.startJourney")}
              <ArrowRight className="w-5 h-5 ml-2" />
            </Button>
          </Link>
        </div>
      </div>
    </section>
  );
}
