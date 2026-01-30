import { useState } from "react";
import { Link } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { Button } from "@/components/ui/button";
import { Slider } from "@/components/ui/slider";
import { ArrowRight, Zap, Leaf, Calendar, Sun, Battery, TrendingUp } from "lucide-react";

export function CalculatorPreview() {
  const { t } = useTranslation();
  const [monthlyBill, setMonthlyBill] = useState([4500]);

  // Simple calculations
  const units = Math.round(monthlyBill[0] / 8);
  const systemSize = Math.max(1, Math.round((units / 120) * 10) / 10);
  const co2Savings = Math.round(systemSize * 1.5 * 10) / 10;
  const panelsNeeded = Math.ceil(systemSize / 0.55);

  return (
    <section className="py-24 md:py-32 relative overflow-hidden">
      {/* Background */}
      <div className="absolute inset-0 bg-gradient-to-br from-slate-900 via-blue-950 to-slate-900" />
      <div className="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.02)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.02)_1px,transparent_1px)] bg-[size:40px_40px]" />
      
      {/* Gradient Orbs */}
      <div className="absolute top-20 right-20 w-[400px] h-[400px] bg-cyan-500/10 rounded-full blur-[100px]" />
      <div className="absolute bottom-20 left-20 w-[300px] h-[300px] bg-blue-500/10 rounded-full blur-[100px]" />

      <div className="container mx-auto px-4 relative z-10">
        <div className="grid lg:grid-cols-2 gap-12 lg:gap-16 items-center">
          {/* Left Content */}
          <div className="text-white">
            <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-cyan-500/10 border border-cyan-500/20 text-cyan-400 text-sm font-semibold mb-6">
              <Sun className="w-4 h-4" />
              {t("calculatorPreview.badge")}
            </div>
            <h2 className="font-display text-3xl md:text-4xl lg:text-5xl font-bold mb-6 leading-tight">
              {t("calculatorPreview.title")}
              <span className="block bg-gradient-to-r from-cyan-400 to-blue-400 bg-clip-text text-transparent">
                {t("calculatorPreview.titleHighlight")}
              </span>
            </h2>
            <p className="text-blue-100/70 text-lg mb-8 leading-relaxed">
              {t("calculatorPreview.subtitle")}
            </p>

            {/* Key Benefits */}
            <div className="space-y-4 mb-8">
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 rounded-xl bg-emerald-500/20 flex items-center justify-center">
                  <TrendingUp className="w-5 h-5 text-emerald-400" />
                </div>
                <div>
                  <p className="font-semibold text-white">{t("calculatorPreview.upTo90")}</p>
                  <p className="text-sm text-blue-200/60">{t("calculatorPreview.upTo90Desc")}</p>
                </div>
              </div>
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 rounded-xl bg-cyan-500/20 flex items-center justify-center">
                  <Battery className="w-5 h-5 text-cyan-400" />
                </div>
                <div>
                  <p className="font-semibold text-white">{t("calculatorPreview.lifespan")}</p>
                  <p className="text-sm text-blue-200/60">{t("calculatorPreview.lifespanDesc")}</p>
                </div>
              </div>
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 rounded-xl bg-teal-500/20 flex items-center justify-center">
                  <Leaf className="w-5 h-5 text-teal-400" />
                </div>
                <div>
                  <p className="font-semibold text-white">{t("calculatorPreview.ecoFriendly")}</p>
                  <p className="text-sm text-blue-200/60">{t("calculatorPreview.ecoFriendlyDesc")}</p>
                </div>
              </div>
            </div>

            <Link to="/calculator">
              <Button className="h-12 px-6 bg-gradient-to-r from-cyan-500 to-blue-500 hover:from-cyan-400 hover:to-blue-400 border-0 shadow-lg shadow-cyan-500/25">
                {t("calculatorPreview.getDetailedAnalysis")}
                <ArrowRight className="w-5 h-5 ml-2" />
              </Button>
            </Link>
          </div>

          {/* Right - Calculator Card */}
          <div className="relative">
            {/* Glow Effect */}
            <div className="absolute inset-0 bg-gradient-to-r from-cyan-500/20 to-blue-500/20 rounded-3xl blur-2xl" />
            
            <div className="relative bg-white/[0.03] backdrop-blur-xl rounded-3xl p-8 border border-white/10">
              {/* Slider Section */}
              <div className="mb-8">
                <label className="block text-sm font-semibold text-blue-200/80 mb-4">
                  {t("calculatorPreview.monthlyUnits")}
                </label>
                <div className="flex items-center gap-3 mb-6">
                  <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-cyan-500/20 to-blue-500/20 flex items-center justify-center">
                    <Zap className="w-6 h-6 text-cyan-400" />
                  </div>
                  <span className="text-5xl font-display font-bold text-white">
                    {monthlyBill[0].toLocaleString()}
                  </span>
                  <span className="text-blue-200/50 text-lg">{t("calculatorPreview.unitsLabel")}</span>
                </div>
                <Slider
                  value={monthlyBill}
                  onValueChange={setMonthlyBill}
                  max={25000}
                  min={1000}
                  step={500}
                  className="w-full"
                />
                <div className="flex justify-between text-sm text-blue-200/40 mt-3">
                  <span>1,000</span>
                  <span>25,000</span>
                </div>
              </div>

              {/* Results Grid */}
              <div className="grid grid-cols-2 gap-4 mb-6">
                <div className="p-4 rounded-2xl bg-white/5 border border-white/10">
                  <div className="flex items-center gap-2 text-cyan-400 mb-2">
                    <Sun className="w-4 h-4" />
                    <span className="text-xs font-semibold uppercase tracking-wider">{t("calculatorPreview.systemSize")}</span>
                  </div>
                  <div className="text-2xl font-display font-bold text-white">
                    {systemSize} kW
                  </div>
                  <div className="text-xs text-blue-200/50 mt-1">{panelsNeeded} {t("calculatorPreview.panels")}</div>
                </div>

                <div className="p-4 rounded-2xl bg-white/5 border border-white/10">
                  <div className="flex items-center gap-2 text-teal-400 mb-2">
                    <Leaf className="w-4 h-4" />
                    <span className="text-xs font-semibold uppercase tracking-wider">{t("calculatorPreview.co2Saved")}</span>
                  </div>
                  <div className="text-2xl font-display font-bold text-white">
                    {co2Savings}T
                  </div>
                  <div className="text-xs text-blue-200/50 mt-1">{t("calculatorPreview.perYear")}</div>
                </div>
              </div>

              {/* System Info Highlight */}
              <div className="p-5 rounded-2xl bg-gradient-to-r from-cyan-500/20 to-blue-500/20 border border-cyan-500/20">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-cyan-300/80 mb-1">{t("calculatorPreview.recommendedSystem")}</p>
                    <p className="text-3xl font-display font-bold text-white">
                      {systemSize} kW
                    </p>
                  </div>
                  <div className="text-right">
                    <p className="text-sm text-cyan-300/80 mb-1">{t("calculatorPreview.panelsNeeded")}</p>
                    <p className="text-2xl font-display font-bold text-cyan-400">
                      {panelsNeeded}
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
