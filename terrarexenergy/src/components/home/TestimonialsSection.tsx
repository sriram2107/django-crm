import { Star, Quote, MapPin, Zap } from "lucide-react";
import { useTranslation } from "react-i18next";

const testimonials = [
  {
    name: "Rajesh Kumar",
    location: "Mumbai, Maharashtra",
    rating: 5,
    text: "SolarMarket made the entire process transparent. I compared 5 vendors and saved ₹50,000 on my 5kW installation. The team was incredibly helpful throughout!",
    textHi: "SolarMarket ने पूरी प्रक्रिया को पारदर्शी बना दिया। मैंने 5 विक्रेताओं की तुलना की और अपने 5kW इंस्टॉलेशन पर ₹50,000 बचाए। टीम पूरे समय अविश्वसनीय रूप से मददगार थी!",
    savings: "₹4,500/month",
    systemSize: "5 kW",
    avatar: "RK",
  },
  {
    name: "Priya Sharma",
    location: "Bangalore, Karnataka",
    rating: 5,
    text: "The solar calculator was incredibly accurate. The vendor I chose through the platform was professional and the installation was seamless. Highly recommend!",
    textHi: "सोलर कैलकुलेटर अविश्वसनीय रूप से सटीक था। प्लेटफॉर्म के माध्यम से मैंने जो विक्रेता चुना वह पेशेवर था और इंस्टॉलेशन सहज था। अत्यधिक अनुशंसित!",
    savings: "₹6,200/month",
    systemSize: "7 kW",
    avatar: "PS",
  },
  {
    name: "Amit Patel",
    location: "Ahmedabad, Gujarat",
    rating: 5,
    text: "I was skeptical at first, but the educational content helped me understand everything. Now I'm generating my own power and loving the savings every month!",
    textHi: "मैं पहले संदेहशील था, लेकिन शैक्षिक सामग्री ने मुझे सब कुछ समझने में मदद की। अब मैं अपनी बिजली पैदा कर रहा हूं और हर महीने बचत का आनंद ले रहा हूं!",
    savings: "₹3,800/month",
    systemSize: "4 kW",
    avatar: "AP",
  },
];

export function TestimonialsSection() {
  const { t, i18n } = useTranslation();
  const isHindi = i18n.language === 'hi';

  const stats = [
    { value: "4.8/5", label: t("testimonials.avgRating") },
    { value: "50,000+", label: t("stats.happyCustomers") },
    { value: "₹200Cr+", label: t("testimonials.totalSavings") },
  ];

  return (
    <section className="py-24 md:py-32 relative overflow-hidden">
      {/* Background */}
      <div className="absolute inset-0 bg-gradient-to-br from-slate-900 via-blue-950 to-slate-900" />
      <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top,rgba(59,130,246,0.1),transparent_50%)]" />
      
      <div className="container mx-auto px-4 relative z-10">
        <div className="text-center mb-16">
          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-cyan-500/10 border border-cyan-500/20 text-cyan-400 text-sm font-semibold mb-6">
            <Star className="w-4 h-4 fill-current" />
            {t("testimonials.badge")}
          </div>
          <h2 className="font-display text-3xl md:text-4xl lg:text-5xl font-bold text-white mb-5">
            {t("testimonials.title")} <span className="bg-gradient-to-r from-cyan-400 to-blue-400 bg-clip-text text-transparent">{t("testimonials.titleHighlight")}</span>
          </h2>
          <p className="text-blue-100/60 text-lg max-w-2xl mx-auto">
            {t("testimonials.subtitle")}
          </p>
        </div>

        {/* Testimonials Grid */}
        <div className="grid md:grid-cols-3 gap-6 mb-16">
          {testimonials.map((testimonial, index) => (
            <div
              key={index}
              className="group relative p-8 rounded-3xl bg-white/[0.03] backdrop-blur-sm border border-white/10 hover:border-cyan-500/30 hover:bg-white/[0.05] transition-all duration-500"
            >
              {/* Quote Icon */}
              <Quote className="absolute top-6 right-6 w-12 h-12 text-cyan-500/10 group-hover:text-cyan-500/20 transition-colors" />
              
              {/* Rating */}
              <div className="flex gap-1 mb-5">
                {[...Array(testimonial.rating)].map((_, i) => (
                  <Star key={i} className="w-5 h-5 fill-cyan-400 text-cyan-400" />
                ))}
              </div>

              {/* Text */}
              <p className="text-blue-100/80 mb-6 leading-relaxed text-[15px]">
                "{isHindi ? testimonial.textHi : testimonial.text}"
              </p>

              {/* Author */}
              <div className="flex items-center gap-4 mb-4">
                <div className="w-12 h-12 rounded-full bg-gradient-to-br from-cyan-500 to-blue-500 flex items-center justify-center font-bold text-white text-sm">
                  {testimonial.avatar}
                </div>
                <div>
                  <p className="font-semibold text-white">{testimonial.name}</p>
                  <p className="text-sm text-blue-200/50 flex items-center gap-1">
                    <MapPin className="w-3 h-3" />
                    {testimonial.location}
                  </p>
                </div>
              </div>

              {/* Stats */}
              <div className="flex gap-3">
                <div className="px-3 py-1.5 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-sm font-medium flex items-center gap-1">
                  <Zap className="w-3 h-3" />
                  {testimonial.savings}
                </div>
                <div className="px-3 py-1.5 rounded-full bg-cyan-500/10 border border-cyan-500/20 text-cyan-400 text-sm font-medium">
                  {testimonial.systemSize}
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Bottom Stats */}
        <div className="flex flex-wrap justify-center gap-8 md:gap-16">
          {stats.map((stat, index) => (
            <div key={index} className="text-center">
              <div className="text-3xl md:text-4xl font-display font-bold text-white mb-1">
                {stat.value}
              </div>
              <div className="text-sm text-blue-200/50">{stat.label}</div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
