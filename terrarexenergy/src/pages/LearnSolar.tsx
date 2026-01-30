import { useTranslation } from "react-i18next";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";
import { 
  BookOpen, 
  Sun, 
  Battery, 
  Wrench, 
  IndianRupee,
  HelpCircle,
  ArrowRight,
  CheckCircle2,
  Zap,
  Clock,
  Leaf
} from "lucide-react";
import { Link } from "react-router-dom";

const panelTypes = [
  {
    name: "Monocrystalline (Mono PERC)",
    nameHi: "मोनोक्रिस्टलाइन (Mono PERC)",
    efficiency: "20-23%",
    description: "Highest efficiency panels made from single-crystal silicon. Best for limited roof space.",
    descriptionHi: "एकल-क्रिस्टल सिलिकॉन से बने उच्चतम दक्षता वाले पैनल। सीमित छत स्थान के लिए सर्वोत्तम।",
    pros: ["Highest efficiency", "Best for limited space", "Longer lifespan", "Better in low light"],
    prosHi: ["उच्चतम दक्षता", "सीमित स्थान के लिए सर्वोत्तम", "लंबा जीवनकाल", "कम रोशनी में बेहतर"],
    bestFor: "Residential installations with space constraints",
    bestForHi: "स्थान की कमी वाले आवासीय इंस्टॉलेशन",
  },
  {
    name: "Polycrystalline",
    nameHi: "पॉलीक्रिस्टलाइन",
    efficiency: "15-17%",
    description: "Made from multiple silicon crystals. Good balance of cost and performance.",
    descriptionHi: "कई सिलिकॉन क्रिस्टल से बना। लागत और प्रदर्शन का अच्छा संतुलन।",
    pros: ["Lower cost", "Good efficiency", "Widely available"],
    prosHi: ["कम लागत", "अच्छी दक्षता", "व्यापक रूप से उपलब्ध"],
    bestFor: "Budget-conscious installations with ample roof space",
    bestForHi: "पर्याप्त छत स्थान के साथ बजट-सचेत इंस्टॉलेशन",
  },
  {
    name: "Bifacial Panels",
    nameHi: "बाइफेशियल पैनल",
    efficiency: "22-27%",
    description: "Generate power from both sides. Higher output in reflective environments.",
    descriptionHi: "दोनों तरफ से बिजली उत्पन्न करें। परावर्तक वातावरण में अधिक आउटपुट।",
    pros: ["Higher energy yield", "Works on both sides", "Better durability"],
    prosHi: ["उच्च ऊर्जा उत्पादन", "दोनों तरफ काम करता है", "बेहतर स्थायित्व"],
    bestFor: "Ground-mounted or elevated installations",
    bestForHi: "जमीन पर लगे या ऊंचे इंस्टॉलेशन",
  },
];

const faqs = [
  {
    question: "How long do solar panels last?",
    questionHi: "सोलर पैनल कितने समय तक चलते हैं?",
    answer: "Solar panels typically last 25-30 years or more. Most manufacturers provide a 25-year performance warranty, guaranteeing at least 80% efficiency after 25 years.",
    answerHi: "सोलर पैनल आमतौर पर 25-30 साल या उससे अधिक समय तक चलते हैं। अधिकांश निर्माता 25 साल की प्रदर्शन वारंटी प्रदान करते हैं।",
  },
  {
    question: "What maintenance do solar panels require?",
    questionHi: "सोलर पैनल को किस रखरखाव की आवश्यकता होती है?",
    answer: "Solar panels require minimal maintenance. Basic care includes periodic cleaning (2-4 times per year) to remove dust and debris.",
    answerHi: "सोलर पैनल को न्यूनतम रखरखाव की आवश्यकता होती है। बुनियादी देखभाल में धूल और मलबे को हटाने के लिए समय-समय पर सफाई (साल में 2-4 बार) शामिल है।",
  },
  {
    question: "How does net metering work?",
    questionHi: "नेट मीटरिंग कैसे काम करता है?",
    answer: "Net metering allows you to export excess solar power to the grid and receive credits on your electricity bill.",
    answerHi: "नेट मीटरिंग आपको अतिरिक्त सौर ऊर्जा को ग्रिड में निर्यात करने और अपने बिजली बिल पर क्रेडिट प्राप्त करने की अनुमति देता है।",
  },
  {
    question: "What government subsidies are available?",
    questionHi: "कौन सी सरकारी सब्सिडी उपलब्ध हैं?",
    answer: "The PM Surya Ghar Yojana provides subsidies for residential rooftop solar: ₹30,000/kW for systems up to 2kW, ₹18,000/kW for 2-3kW capacity, and a fixed subsidy of ₹78,000 for 3-10kW systems.",
    answerHi: "पीएम सूर्य घर योजना आवासीय रूफटॉप सोलर के लिए सब्सिडी प्रदान करती है: 2kW तक के सिस्टम के लिए ₹30,000/kW, 2-3kW क्षमता के लिए ₹18,000/kW, और 3-10kW सिस्टम के लिए ₹78,000 की निश्चित सब्सिडी।",
  },
  {
    question: "Can solar panels work during power cuts?",
    questionHi: "क्या सोलर पैनल बिजली कटौती के दौरान काम कर सकते हैं?",
    answer: "Standard grid-tied systems shut down during power cuts for safety. However, you can add a battery backup system (hybrid solar system) to have power during outages.",
    answerHi: "मानक ग्रिड-टाइड सिस्टम सुरक्षा के लिए बिजली कटौती के दौरान बंद हो जाते हैं। हालांकि, आप आउटेज के दौरान बिजली पाने के लिए बैटरी बैकअप सिस्टम (हाइब्रिड सोलर सिस्टम) जोड़ सकते हैं।",
  },
  {
    question: "How much roof space do I need?",
    questionHi: "मुझे कितनी छत की जगह चाहिए?",
    answer: "Approximately 100 sq. ft. of shadow-free roof area is needed per kW of solar panels. For a typical 3kW residential system, you'd need about 300 sq. ft.",
    answerHi: "प्रति kW सोलर पैनल के लिए लगभग 100 वर्ग फुट छाया-मुक्त छत क्षेत्र की आवश्यकता होती है। एक सामान्य 3kW आवासीय प्रणाली के लिए, आपको लगभग 300 वर्ग फुट की आवश्यकता होगी।",
  },
];

const installationSteps = [
  { step: 1, title: "Site Assessment", titleHi: "साइट मूल्यांकन", description: "Technical evaluation of roof structure, orientation, shading, and electrical infrastructure.", descriptionHi: "छत की संरचना, ओरिएंटेशन, छायांकन और विद्युत बुनियादी ढांचे का तकनीकी मूल्यांकन।", duration: "1-2 days" },
  { step: 2, title: "System Design", titleHi: "सिस्टम डिजाइन", description: "Custom solar system design based on consumption patterns and available roof space.", descriptionHi: "खपत पैटर्न और उपलब्ध छत स्थान के आधार पर कस्टम सोलर सिस्टम डिजाइन।", duration: "2-3 days" },
  { step: 3, title: "Approvals & Permits", titleHi: "अनुमोदन और परमिट", description: "DISCOM application for net metering and local permits if required.", descriptionHi: "नेट मीटरिंग के लिए DISCOM आवेदन और यदि आवश्यक हो तो स्थानीय परमिट।", duration: "7-15 days" },
  { step: 4, title: "Installation", titleHi: "इंस्टॉलेशन", description: "Mounting structure installation, panel placement, wiring, and inverter setup.", descriptionHi: "माउंटिंग स्ट्रक्चर इंस्टॉलेशन, पैनल प्लेसमेंट, वायरिंग और इनवर्टर सेटअप।", duration: "1-3 days" },
  { step: 5, title: "Inspection", titleHi: "निरीक्षण", description: "DISCOM inspection and meter installation for net metering.", descriptionHi: "नेट मीटरिंग के लिए DISCOM निरीक्षण और मीटर इंस्टॉलेशन।", duration: "7-14 days" },
  { step: 6, title: "Commissioning", titleHi: "कमीशनिंग", description: "System activation, grid synchronization, and handover to customer.", descriptionHi: "सिस्टम एक्टिवेशन, ग्रिड सिंक्रनाइज़ेशन और ग्राहक को हैंडओवर।", duration: "1 day" },
];

const LearnSolar = () => {
  const { t, i18n } = useTranslation();
  const isHindi = i18n.language === 'hi';

  return (
    <div className="min-h-screen bg-background">
      <Navbar />
      
      <main className="pt-20">
        {/* Hero */}
        <section className="py-12 md:py-20 gradient-hero">
          <div className="container mx-auto px-4">
            <div className="max-w-3xl mx-auto text-center text-primary-foreground">
              <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-primary-foreground/10 backdrop-blur-sm mb-6">
                <BookOpen className="w-4 h-4" />
                <span className="text-sm font-medium">{t("learn.badge")}</span>
              </div>
              <h1 className="font-display text-3xl md:text-5xl font-bold mb-4">
                {t("learn.title")}
              </h1>
              <p className="text-lg text-primary-foreground/80">
                {t("learn.subtitle")}
              </p>
            </div>
          </div>
        </section>

        {/* Quick Stats */}
        <section className="py-8 bg-card border-b border-border">
          <div className="container mx-auto px-4">
            <div className="grid grid-cols-2 md:grid-cols-4 gap-6 text-center">
              <div>
                <Zap className="w-8 h-8 text-primary mx-auto mb-2" />
                <p className="text-2xl font-display font-bold text-foreground">25+ {t("common.years")}</p>
                <p className="text-sm text-muted-foreground">{t("learn.panelLifespan")}</p>
              </div>
              <div>
                <IndianRupee className="w-8 h-8 text-solar-green mx-auto mb-2" />
                <p className="text-2xl font-display font-bold text-foreground">₹78,000</p>
                <p className="text-sm text-muted-foreground">{t("learn.maxSubsidy")}</p>
              </div>
              <div>
                <Leaf className="w-8 h-8 text-solar-sky mx-auto mb-2" />
                <p className="text-2xl font-display font-bold text-foreground">1.5 Tons</p>
                <p className="text-sm text-muted-foreground">{t("learn.co2SavedKw")}</p>
              </div>
              <div>
                <Clock className="w-8 h-8 text-accent mx-auto mb-2" />
                <p className="text-2xl font-display font-bold text-foreground">4-6 {t("common.years")}</p>
                <p className="text-sm text-muted-foreground">{t("learn.avgPayback")}</p>
              </div>
            </div>
          </div>
        </section>

        {/* Content Tabs */}
        <section className="py-12 md:py-20">
          <div className="container mx-auto px-4">
            <Tabs defaultValue="panels" className="max-w-5xl mx-auto">
              <TabsList className="grid grid-cols-2 md:grid-cols-4 w-full mb-8">
                <TabsTrigger value="panels" className="gap-2">
                  <Sun className="w-4 h-4" />
                  {t("learn.solarPanels")}
                </TabsTrigger>
                <TabsTrigger value="installation" className="gap-2">
                  <Wrench className="w-4 h-4" />
                  {t("learn.installation")}
                </TabsTrigger>
                <TabsTrigger value="subsidies" className="gap-2">
                  <IndianRupee className="w-4 h-4" />
                  {t("learn.subsidies")}
                </TabsTrigger>
                <TabsTrigger value="faq" className="gap-2">
                  <HelpCircle className="w-4 h-4" />
                  {t("learn.faq")}
                </TabsTrigger>
              </TabsList>

              {/* Panels Tab */}
              <TabsContent value="panels">
                <div className="space-y-8">
                  <div className="text-center mb-8">
                    <h2 className="font-display text-2xl md:text-3xl font-bold text-foreground mb-4">
                      {t("learn.panelTypesTitle")}
                    </h2>
                    <p className="text-muted-foreground max-w-2xl mx-auto">
                      {t("learn.panelTypesSubtitle")}
                    </p>
                  </div>

                  <div className="grid md:grid-cols-3 gap-6">
                    {panelTypes.map((panel, index) => (
                      <div key={index} className="bg-card rounded-2xl border border-border p-6 hover:shadow-card transition-shadow">
                        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-primary/10 text-primary text-sm font-medium mb-4">
                          {panel.efficiency} {t("learn.efficiency")}
                        </div>
                        <h3 className="font-display text-xl font-bold text-foreground mb-3">
                          {isHindi ? panel.nameHi : panel.name}
                        </h3>
                        <p className="text-muted-foreground text-sm mb-4">
                          {isHindi ? panel.descriptionHi : panel.description}
                        </p>
                        <div className="space-y-3">
                          <div>
                            <p className="text-sm font-medium text-solar-green mb-2">{t("learn.advantages")}</p>
                            <ul className="space-y-1">
                              {(isHindi ? panel.prosHi : panel.pros).map((pro, i) => (
                                <li key={i} className="text-sm text-muted-foreground flex items-center gap-2">
                                  <CheckCircle2 className="w-4 h-4 text-solar-green" />
                                  {pro}
                                </li>
                              ))}
                            </ul>
                          </div>
                          <div>
                            <p className="text-sm font-medium text-foreground mb-2">{t("learn.bestFor")}</p>
                            <p className="text-sm text-muted-foreground">{isHindi ? panel.bestForHi : panel.bestFor}</p>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>

                  {/* Inverters Section */}
                  <div className="bg-secondary/30 rounded-2xl p-8 mt-8">
                    <h3 className="font-display text-xl font-bold text-foreground mb-4">
                      {t("learn.solarInverters")}
                    </h3>
                    <div className="grid md:grid-cols-3 gap-6">
                      <div className="bg-card rounded-xl p-5 border border-border">
                        <Battery className="w-8 h-8 text-primary mb-3" />
                        <h4 className="font-semibold mb-2">{t("learn.onGridInverter")}</h4>
                        <p className="text-sm text-muted-foreground">
                          {t("learn.onGridDesc")}
                        </p>
                      </div>
                      <div className="bg-card rounded-xl p-5 border border-border">
                        <Battery className="w-8 h-8 text-accent mb-3" />
                        <h4 className="font-semibold mb-2">{t("learn.hybridInverter")}</h4>
                        <p className="text-sm text-muted-foreground">
                          {t("learn.hybridDesc")}
                        </p>
                      </div>
                      <div className="bg-card rounded-xl p-5 border border-border">
                        <Battery className="w-8 h-8 text-solar-green mb-3" />
                        <h4 className="font-semibold mb-2">{t("learn.offGridInverter")}</h4>
                        <p className="text-sm text-muted-foreground">
                          {t("learn.offGridDesc")}
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
              </TabsContent>

              {/* Installation Tab */}
              <TabsContent value="installation">
                <div className="space-y-8">
                  <div className="text-center mb-8">
                    <h2 className="font-display text-2xl md:text-3xl font-bold text-foreground mb-4">
                      {t("learn.installationProcess")}
                    </h2>
                    <p className="text-muted-foreground max-w-2xl mx-auto">
                      {t("learn.installationSubtitle")}
                    </p>
                  </div>

                  <div className="relative">
                    {installationSteps.map((item, index) => (
                      <div key={index} className="flex gap-6 mb-8 last:mb-0">
                        <div className="relative flex flex-col items-center">
                          <div className="w-12 h-12 rounded-full gradient-hero flex items-center justify-center text-primary-foreground font-bold">
                            {item.step}
                          </div>
                          {index < installationSteps.length - 1 && (
                            <div className="w-0.5 h-full bg-border absolute top-12" />
                          )}
                        </div>
                        <div className="flex-1 bg-card rounded-xl border border-border p-6 -mt-1">
                          <div className="flex justify-between items-start mb-2">
                            <h3 className="font-display text-lg font-bold text-foreground">
                              {isHindi ? item.titleHi : item.title}
                            </h3>
                            <span className="text-sm text-muted-foreground bg-secondary px-3 py-1 rounded-full">
                              {item.duration}
                            </span>
                          </div>
                          <p className="text-muted-foreground">{isHindi ? item.descriptionHi : item.description}</p>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </TabsContent>

              {/* Subsidies Tab */}
              <TabsContent value="subsidies" id="subsidies">
                <div className="space-y-8">
                  <div className="text-center mb-8">
                    <h2 className="font-display text-2xl md:text-3xl font-bold text-foreground mb-4">
                      {t("learn.subsidyTitle")}
                    </h2>
                    <p className="text-muted-foreground max-w-2xl mx-auto">
                      {t("learn.subsidySubtitle")}
                    </p>
                  </div>

                  <div className="bg-gradient-to-br from-solar-cyan/10 to-primary/10 rounded-2xl p-8 border border-accent/20">
                    <div className="flex items-center gap-3 mb-6">
                      <div className="w-12 h-12 rounded-xl gradient-solar flex items-center justify-center">
                        <IndianRupee className="w-6 h-6 text-accent-foreground" />
                      </div>
                      <div>
                        <h3 className="font-display text-xl font-bold text-foreground">{t("learn.pmSuryaGhar")}</h3>
                        <p className="text-sm text-muted-foreground">{t("learn.centralGovtScheme")}</p>
                      </div>
                    </div>

                    <div className="grid md:grid-cols-3 gap-4 mb-6">
                      <div className="bg-card rounded-xl p-5 border border-border">
                        <p className="text-sm text-muted-foreground mb-2">{t("learn.upTo2kw")}</p>
                        <p className="text-2xl font-display font-bold text-foreground">₹30,000/kW</p>
                        <p className="text-sm text-solar-green mt-1">{t("learn.max60k")}</p>
                      </div>
                      <div className="bg-card rounded-xl p-5 border border-border">
                        <p className="text-sm text-muted-foreground mb-2">2 kW to 3 kW</p>
                        <p className="text-2xl font-display font-bold text-foreground">₹18,000/kW</p>
                        <p className="text-sm text-solar-green mt-1">{t("learn.forAdditionalKw")}</p>
                      </div>
                      <div className="bg-card rounded-xl p-5 border border-border">
                        <p className="text-sm text-muted-foreground mb-2">3 kW to 10 kW</p>
                        <p className="text-2xl font-display font-bold text-foreground">₹78,000</p>
                        <p className="text-sm text-solar-green mt-1">{t("learn.fixedSubsidy")}</p>
                      </div>
                    </div>

                    <div className="flex flex-wrap gap-4">
                      <div className="flex items-center gap-2 text-sm text-muted-foreground">
                        <CheckCircle2 className="w-4 h-4 text-solar-green" />
                        {t("learn.onlyResidential")}
                      </div>
                      <div className="flex items-center gap-2 text-sm text-muted-foreground">
                        <CheckCircle2 className="w-4 h-4 text-solar-green" />
                        {t("learn.gridConnected")}
                      </div>
                      <div className="flex items-center gap-2 text-sm text-muted-foreground">
                        <CheckCircle2 className="w-4 h-4 text-solar-green" />
                        {t("learn.throughDiscom")}
                      </div>
                    </div>
                  </div>
                </div>
              </TabsContent>

              {/* FAQ Tab */}
              <TabsContent value="faq" id="faq">
                <div className="space-y-8">
                  <div className="text-center mb-8">
                    <h2 className="font-display text-2xl md:text-3xl font-bold text-foreground mb-4">
                      {t("learn.faqTitle")}
                    </h2>
                    <p className="text-muted-foreground max-w-2xl mx-auto">
                      {t("learn.faqSubtitle")}
                    </p>
                  </div>

                  <Accordion type="single" collapsible className="space-y-4">
                    {faqs.map((faq, index) => (
                      <AccordionItem key={index} value={`item-${index}`} className="bg-card rounded-xl border border-border px-6">
                        <AccordionTrigger className="text-left font-semibold hover:no-underline">
                          {isHindi ? faq.questionHi : faq.question}
                        </AccordionTrigger>
                        <AccordionContent className="text-muted-foreground">
                          {isHindi ? faq.answerHi : faq.answer}
                        </AccordionContent>
                      </AccordionItem>
                    ))}
                  </Accordion>
                </div>
              </TabsContent>
            </Tabs>
          </div>
        </section>

        {/* CTA */}
        <section className="py-12 bg-secondary/30">
          <div className="container mx-auto px-4 text-center">
            <h2 className="font-display text-2xl md:text-3xl font-bold text-foreground mb-4">
              {t("learn.ctaTitle")}
            </h2>
            <p className="text-muted-foreground mb-6 max-w-xl mx-auto">
              {t("learn.ctaSubtitle")}
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link to="/calculator">
                <Button variant="gradient" size="lg">
                  <Sun className="w-5 h-5" />
                  {t("cta.calculateSavings")}
                </Button>
              </Link>
              <Link to="/vendors">
                <Button variant="outline" size="lg">
                  {t("cta.browseVendors")}
                  <ArrowRight className="w-5 h-5" />
                </Button>
              </Link>
            </div>
          </div>
        </section>
      </main>

      <Footer />
    </div>
  );
};

export default LearnSolar;
