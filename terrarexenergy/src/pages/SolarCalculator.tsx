import { useState } from "react";
import { useTranslation } from "react-i18next";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { Button } from "@/components/ui/button";
import { Slider } from "@/components/ui/slider";
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group";
import { Label } from "@/components/ui/label";
import { Input } from "@/components/ui/input";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { 
  Calculator, 
  Zap, 
  Leaf, 
  Sun, 
  Battery,
  Home,
  Building2,
  ArrowRight
} from "lucide-react";
import { Link } from "react-router-dom";

const states = [
  "Maharashtra", "Karnataka", "Tamil Nadu", "Gujarat", "Rajasthan", 
  "Delhi", "Uttar Pradesh", "Madhya Pradesh", "West Bengal", "Telangana"
];

const SolarCalculator = () => {
  const { t } = useTranslation();
  const [connectionType, setConnectionType] = useState("residential");
  const [inputMethod, setInputMethod] = useState("bill");
  const [monthlyBill, setMonthlyBill] = useState([3000]);
  const [monthlyUnits, setMonthlyUnits] = useState([300]);
  const [roofArea, setRoofArea] = useState("");
  const [state, setState] = useState("");

  // Calculate values
  const billAmount = inputMethod === "bill" ? monthlyBill[0] : monthlyUnits[0] * 8;
  const units = inputMethod === "bill" ? Math.round(monthlyBill[0] / 8) : monthlyUnits[0];
  const systemSize = Math.max(1, Math.round((units / 120) * 10) / 10);
  const co2Savings = Math.round(systemSize * 1.5 * 10) / 10;
  const panelsNeeded = Math.ceil(systemSize / 0.55);

  return (
    <div className="min-h-screen bg-background">
      <Navbar />
      
      <main className="pt-20">
        {/* Hero */}
        <section className="py-12 md:py-20 gradient-hero">
          <div className="container mx-auto px-4">
            <div className="max-w-3xl mx-auto text-center text-primary-foreground">
              <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-primary-foreground/10 backdrop-blur-sm mb-6">
                <Calculator className="w-4 h-4" />
                <span className="text-sm font-medium">{t("calculator.badge")}</span>
              </div>
              <h1 className="font-display text-3xl md:text-5xl font-bold mb-4">
                {t("calculator.title")}
              </h1>
              <p className="text-lg text-primary-foreground/80">
                {t("calculator.subtitle")}
              </p>
            </div>
          </div>
        </section>

        {/* Calculator Section */}
        <section className="py-12 md:py-20">
          <div className="container mx-auto px-4">
            <div className="grid lg:grid-cols-2 gap-8 max-w-6xl mx-auto">
              {/* Input Panel */}
              <div className="bg-card rounded-2xl shadow-card border border-border p-6 md:p-8">
                <h2 className="font-display text-2xl font-bold text-foreground mb-6">
                  {t("calculator.enterDetails")}
                </h2>

                {/* Connection Type */}
                <div className="mb-8">
                  <Label className="text-sm font-medium text-foreground mb-3 block">
                    {t("calculator.connectionType")}
                  </Label>
                  <RadioGroup 
                    value={connectionType} 
                    onValueChange={setConnectionType}
                    className="grid grid-cols-2 gap-4"
                  >
                    <div className={`flex items-center gap-3 p-4 rounded-xl border-2 cursor-pointer transition-all ${connectionType === 'residential' ? 'border-primary bg-primary/5' : 'border-border hover:border-primary/50'}`}>
                      <RadioGroupItem value="residential" id="residential" />
                      <Label htmlFor="residential" className="flex items-center gap-2 cursor-pointer">
                        <Home className="w-5 h-5 text-primary" />
                        <span>{t("calculator.residential")}</span>
                      </Label>
                    </div>
                    <div className={`flex items-center gap-3 p-4 rounded-xl border-2 cursor-pointer transition-all ${connectionType === 'commercial' ? 'border-primary bg-primary/5' : 'border-border hover:border-primary/50'}`}>
                      <RadioGroupItem value="commercial" id="commercial" />
                      <Label htmlFor="commercial" className="flex items-center gap-2 cursor-pointer">
                        <Building2 className="w-5 h-5 text-primary" />
                        <span>{t("calculator.commercial")}</span>
                      </Label>
                    </div>
                  </RadioGroup>
                </div>

                {/* Input Method Toggle */}
                <div className="mb-6">
                  <Label className="text-sm font-medium text-foreground mb-3 block">
                    {t("calculator.calculateBy")}
                  </Label>
                  <div className="flex gap-2 p-1 bg-muted rounded-lg">
                    <button
                      onClick={() => setInputMethod("bill")}
                      className={`flex-1 py-2 px-4 rounded-md text-sm font-medium transition-all ${inputMethod === 'bill' ? 'bg-card shadow-sm text-foreground' : 'text-muted-foreground'}`}
                    >
                      {t("calculator.billAmount")}
                    </button>
                    <button
                      onClick={() => setInputMethod("units")}
                      className={`flex-1 py-2 px-4 rounded-md text-sm font-medium transition-all ${inputMethod === 'units' ? 'bg-card shadow-sm text-foreground' : 'text-muted-foreground'}`}
                    >
                      {t("calculator.units")}
                    </button>
                  </div>
                </div>

                {/* Slider Input */}
                {inputMethod === "bill" ? (
                  <div className="mb-8">
                    <div className="flex items-center justify-between mb-4">
                      <Label className="text-sm font-medium text-foreground">
                        {t("calculator.monthlyBill")}
                      </Label>
                      <div className="flex items-center gap-1 text-2xl font-display font-bold text-foreground">
                        <Zap className="w-5 h-5" />
                        {monthlyBill[0].toLocaleString()} {t("calculator.units")}
                      </div>
                    </div>
                    <Slider
                      value={monthlyBill}
                      onValueChange={setMonthlyBill}
                      max={50000}
                      min={500}
                      step={100}
                      className="w-full"
                    />
                    <div className="flex justify-between text-sm text-muted-foreground mt-2">
                      <span>500</span>
                      <span>50,000</span>
                    </div>
                  </div>
                ) : (
                  <div className="mb-8">
                    <div className="flex items-center justify-between mb-4">
                      <Label className="text-sm font-medium text-foreground">
                        {t("calculator.monthlyUnits")}
                      </Label>
                      <div className="flex items-center gap-1 text-2xl font-display font-bold text-foreground">
                        <Zap className="w-5 h-5" />
                        {monthlyUnits[0]} kWh
                      </div>
                    </div>
                    <Slider
                      value={monthlyUnits}
                      onValueChange={setMonthlyUnits}
                      max={5000}
                      min={50}
                      step={10}
                      className="w-full"
                    />
                    <div className="flex justify-between text-sm text-muted-foreground mt-2">
                      <span>50 kWh</span>
                      <span>5,000 kWh</span>
                    </div>
                  </div>
                )}

                {/* Location */}
                <div className="mb-8">
                  <Label className="text-sm font-medium text-foreground mb-3 block">
                    {t("calculator.stateLabel")}
                  </Label>
                  <Select value={state} onValueChange={setState}>
                    <SelectTrigger>
                      <SelectValue placeholder={t("calculator.selectState")} />
                    </SelectTrigger>
                    <SelectContent>
                      {states.map((s) => (
                        <SelectItem key={s} value={s}>{s}</SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>

                {/* Roof Area */}
                <div className="mb-6">
                  <Label className="text-sm font-medium text-foreground mb-3 block">
                    {t("calculator.roofArea")}
                  </Label>
                  <Input
                    type="number"
                    placeholder="e.g., 500"
                    value={roofArea}
                    onChange={(e) => setRoofArea(e.target.value)}
                  />
                  <p className="text-xs text-muted-foreground mt-2">
                    {t("calculator.roofAreaHint")}
                  </p>
                </div>
              </div>

              {/* Results Panel */}
              <div className="space-y-6">
                {/* System Size Card */}
                <div className="bg-card rounded-2xl shadow-card border border-border p-6">
                  <h3 className="font-display text-lg font-semibold text-foreground mb-4">
                    {t("calculator.recommendedSystem")}
                  </h3>
                  <div className="grid grid-cols-2 gap-4">
                    <div className="p-4 rounded-xl bg-primary/5 border border-primary/10">
                      <div className="flex items-center gap-2 text-primary mb-2">
                        <Sun className="w-5 h-5" />
                        <span className="text-sm font-medium">{t("calculator.systemSize")}</span>
                      </div>
                      <div className="text-3xl font-display font-bold text-foreground">
                        {systemSize} kW
                      </div>
                    </div>
                    <div className="p-4 rounded-xl bg-accent/5 border border-accent/10">
                      <div className="flex items-center gap-2 text-accent mb-2">
                        <Battery className="w-5 h-5" />
                        <span className="text-sm font-medium">{t("calculator.panelsNeeded")}</span>
                      </div>
                      <div className="text-3xl font-display font-bold text-foreground">
                        {panelsNeeded}
                      </div>
                    </div>
                  </div>
                </div>

                {/* Environmental Impact Card */}
                <div className="bg-card rounded-xl shadow-card border border-border p-4">
                  <div className="flex items-center gap-2 text-solar-sky mb-2">
                    <Leaf className="w-5 h-5" />
                    <span className="text-sm font-medium">{t("calculator.co2Reduced")}</span>
                  </div>
                  <div className="text-2xl font-display font-bold text-foreground">
                    {co2Savings}T/{t("common.year")}
                  </div>
                </div>

                {/* CTA */}
                <Link to="/vendors" className="flex">
                  <Button variant="gradient" size="lg" className="w-full">
                    {t("calculator.findVendors")} {systemSize} kW {t("calculator.system")}
                    <ArrowRight className="w-5 h-5" />
                  </Button>
                </Link>
              </div>
            </div>
          </div>
        </section>

        {/* Info Section */}
        <section className="py-12 bg-secondary/30">
          <div className="container mx-auto px-4">
            <div className="max-w-4xl mx-auto">
              <h2 className="font-display text-2xl font-bold text-foreground mb-6 text-center">
                {t("calculator.understandingTitle")}
              </h2>
              <div className="grid md:grid-cols-2 gap-6">
                <div className="bg-card rounded-xl p-6 border border-border">
                  <Sun className="w-8 h-8 text-primary mb-3" />
                  <h3 className="font-semibold mb-2">{t("calculator.systemSizing")}</h3>
                  <p className="text-sm text-muted-foreground">
                    {t("calculator.systemSizingDesc")}
                  </p>
                </div>
                <div className="bg-card rounded-xl p-6 border border-border">
                  <Leaf className="w-8 h-8 text-solar-green mb-3" />
                  <h3 className="font-semibold mb-2">{t("calculator.environmentalImpact")}</h3>
                  <p className="text-sm text-muted-foreground">
                    {t("calculator.environmentalImpactDesc")}
                  </p>
                </div>
              </div>
            </div>
          </div>
        </section>
      </main>

      <Footer />
    </div>
  );
};

export default SolarCalculator;
