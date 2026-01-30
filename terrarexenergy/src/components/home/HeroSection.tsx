import { Link } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { Button } from "@/components/ui/button";
import { ArrowRight, Play, Sun, Zap, Shield, CheckCircle2, Sparkles } from "lucide-react";

export function HeroSection() {
  const { t } = useTranslation();

  const stats = [
    { value: "500+", label: t("stats.verifiedVendors"), icon: Shield },
    { value: "50K+", label: t("stats.happyCustomers"), icon: CheckCircle2 },
    { value: "4.8★", label: t("stats.averageRating"), icon: Sparkles },
  ];

  const trustedBy = [
    "Tata Power", "Adani Solar", "Luminous", "Havells", "Waaree"
  ];

  return (
    <section className="relative min-h-screen overflow-hidden bg-gradient-to-br from-slate-900 via-blue-900 to-slate-900 flex items-center">
      {/* Animated Background Elements */}
      <div className="absolute inset-0">
        {/* Gradient Orbs */}
        <div className="absolute top-20 left-10 w-[500px] h-[500px] bg-blue-500/20 rounded-full blur-[120px] animate-pulse-slow" />
        <div className="absolute bottom-20 right-10 w-[600px] h-[600px] bg-cyan-500/15 rounded-full blur-[120px] animate-pulse-slow" style={{ animationDelay: '2s' }} />
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] bg-blue-600/10 rounded-full blur-[150px]" />
        
        {/* Grid Pattern */}
        <div className="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.02)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.02)_1px,transparent_1px)] bg-[size:60px_60px]" />
        
        {/* Floating Elements */}
        <div className="absolute top-1/4 right-[15%] w-16 h-16 opacity-30 animate-pulse" style={{ animationDuration: '4s' }}>
          <div className="w-full h-full rounded-2xl bg-gradient-to-br from-cyan-400/50 to-blue-500/50 rotate-12 blur-sm" />
        </div>
        <div className="absolute bottom-1/3 left-[10%] w-12 h-12 opacity-20 animate-pulse" style={{ animationDuration: '5s' }}>
          <div className="w-full h-full rounded-2xl bg-gradient-to-br from-blue-400/50 to-indigo-500/50 -rotate-12 blur-sm" />
        </div>
        <div className="absolute top-[60%] right-[8%] w-10 h-10 opacity-25 animate-pulse" style={{ animationDuration: '6s' }}>
          <div className="w-full h-full rounded-xl bg-gradient-to-br from-cyan-500/40 to-blue-600/40 rotate-45 blur-sm" />
        </div>
      </div>

      <div className="container mx-auto px-4 pt-28 pb-16 relative z-10">
        <div className="max-w-5xl mx-auto text-center">
          {/* Top Badge */}
          <div className="inline-flex items-center gap-2 px-5 py-2.5 rounded-full bg-white/10 backdrop-blur-md border border-white/20 mb-8 animate-fade-in">
            <div className="flex items-center justify-center w-6 h-6 rounded-full bg-gradient-to-r from-cyan-400 to-blue-500">
              <Sun className="w-3.5 h-3.5 text-white" />
            </div>
            <span className="text-sm font-semibold text-white/90">
              {t("hero.badge")}
            </span>
            <span className="px-2 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 text-xs font-bold">
              {t("hero.new")}
            </span>
          </div>

          {/* Main Headline */}
          <h1 className="font-display text-4xl sm:text-5xl md:text-6xl lg:text-7xl font-bold text-white mb-6 leading-[1.1] !leading-tight animate-fade-in" style={{ animationDelay: "0.1s" }}>
            {t("hero.title")}
            <span className="block mt-2 bg-gradient-to-r from-cyan-400 via-blue-400 to-cyan-300 bg-clip-text text-transparent">
              {t("hero.titleHighlight")}
            </span>
          </h1>

          {/* Subheadline */}
          <p className="text-lg md:text-xl text-blue-100/70 mb-10 max-w-2xl mx-auto leading-relaxed animate-fade-in" style={{ animationDelay: "0.2s" }}>
            {t("hero.subtitle")}
            <span className="text-cyan-300 font-semibold"> {t("hero.saveUpTo")}</span> {t("hero.onBills")}
          </p>

          {/* CTA Buttons */}
          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 mb-16 animate-fade-in" style={{ animationDelay: "0.3s" }}>
            <Link to="/calculator">
              <Button className="h-14 px-8 text-base font-semibold bg-gradient-to-r from-cyan-500 to-blue-500 hover:from-cyan-400 hover:to-blue-400 border-0 shadow-lg shadow-cyan-500/25 hover:shadow-cyan-400/40 transition-all duration-300 hover:scale-105">
                {t("hero.calculateSavings")}
                <ArrowRight className="w-5 h-5 ml-2" />
              </Button>
            </Link>
            <Link to="/learn">
              <Button variant="outline" className="h-14 px-8 text-base font-semibold bg-white/5 border-white/20 text-white hover:bg-white/10 hover:border-white/30 backdrop-blur-sm">
                <Play className="w-5 h-5 mr-2 fill-current" />
                {t("hero.watchHow")}
              </Button>
            </Link>
          </div>

          {/* Stats Grid */}
          <div className="grid grid-cols-2 md:grid-cols-3 gap-4 md:gap-6 max-w-4xl mx-auto animate-fade-in" style={{ animationDelay: "0.4s" }}>
            {stats.map((stat, index) => (
              <div 
                key={index} 
                className="group relative p-5 rounded-2xl bg-white/5 backdrop-blur-sm border border-white/10 hover:bg-white/10 hover:border-white/20 transition-all duration-300"
              >
                <div className="flex items-center justify-center w-10 h-10 rounded-xl bg-gradient-to-br from-cyan-500/20 to-blue-500/20 mb-3 mx-auto group-hover:scale-110 transition-transform">
                  <stat.icon className="w-5 h-5 text-cyan-400" />
                </div>
                <div className="text-2xl md:text-3xl font-display font-bold text-white mb-1">
                  {stat.value}
                </div>
                <div className="text-sm text-blue-200/60">{stat.label}</div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
