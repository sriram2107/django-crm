import { useState } from "react";
import { useTranslation } from "react-i18next";
import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Badge } from "@/components/ui/badge";
import { 
  Search, 
  MapPin, 
  Star, 
  Shield, 
  Award,
  Phone,
  ArrowRight,
  SlidersHorizontal,
  CheckCircle2,
  Clock,
  Zap
} from "lucide-react";
import { Link } from "react-router-dom";

const vendors = [
  {
    id: 1,
    name: "SunPower Solutions",
    rating: 4.9,
    reviews: 342,
    verified: true,
    premium: true,
    location: "Mumbai, Maharashtra",
    experience: "8 years",
    installations: "2,500+",
    
    brands: ["Jinko Solar", "Growatt", "Havells"],
    warranty: "25 years panel, 10 years inverter",
    responseTime: "< 2 hours",
    services: ["Rooftop Solar", "AMC", "Net Metering"],
    image: "https://images.unsplash.com/photo-1509391366360-2e959784a276?w=400&h=200&fit=crop",
  },
  {
    id: 2,
    name: "GreenTech Energy",
    rating: 4.8,
    reviews: 256,
    verified: true,
    premium: false,
    location: "Pune, Maharashtra",
    experience: "6 years",
    installations: "1,800+",
    
    brands: ["Trina Solar", "Sungrow", "Polycab"],
    warranty: "25 years panel, 8 years inverter",
    responseTime: "< 4 hours",
    services: ["Rooftop Solar", "Battery Storage", "Maintenance"],
    image: "https://images.unsplash.com/photo-1508514177221-188b1cf16e9d?w=400&h=200&fit=crop",
  },
  {
    id: 3,
    name: "Solar India Pvt Ltd",
    rating: 4.7,
    reviews: 189,
    verified: true,
    premium: true,
    location: "Bangalore, Karnataka",
    experience: "10 years",
    installations: "4,200+",
    
    brands: ["Canadian Solar", "SMA", "Luminous"],
    warranty: "25 years panel, 12 years inverter",
    responseTime: "< 1 hour",
    services: ["Residential", "Commercial", "Industrial"],
    image: "https://images.unsplash.com/photo-1559302504-64aae6ca6b6d?w=400&h=200&fit=crop",
  },
  {
    id: 4,
    name: "EcoSun Systems",
    rating: 4.6,
    reviews: 134,
    verified: true,
    premium: false,
    location: "Chennai, Tamil Nadu",
    experience: "5 years",
    installations: "950+",
    
    brands: ["LONGi", "Delta", "Waaree"],
    warranty: "25 years panel, 7 years inverter",
    responseTime: "< 6 hours",
    services: ["Rooftop Solar", "On-grid Systems"],
    image: "https://images.unsplash.com/photo-1521618755572-156ae0cdd74d?w=400&h=200&fit=crop",
  },
  {
    id: 5,
    name: "PowerMax Solar",
    rating: 4.8,
    reviews: 278,
    verified: true,
    premium: true,
    location: "Ahmedabad, Gujarat",
    experience: "7 years",
    installations: "3,100+",
    
    brands: ["JA Solar", "Fronius", "Adani"],
    warranty: "25 years panel, 10 years inverter",
    responseTime: "< 3 hours",
    services: ["Rooftop Solar", "Ground Mount", "AMC"],
    image: "https://images.unsplash.com/photo-1497440001374-f26997328c1b?w=400&h=200&fit=crop",
  },
  {
    id: 6,
    name: "BrightFuture Energy",
    rating: 4.5,
    reviews: 98,
    verified: true,
    premium: false,
    location: "Hyderabad, Telangana",
    experience: "4 years",
    installations: "620+",
    
    brands: ["Vikram Solar", "Goodwe", "Exide"],
    warranty: "25 years panel, 5 years inverter",
    responseTime: "Same day",
    services: ["Residential Solar", "Maintenance"],
    image: "https://images.unsplash.com/photo-1566093097221-ac2335b09e70?w=400&h=200&fit=crop",
  },
];

const states = [
  "All States", "Maharashtra", "Karnataka", "Tamil Nadu", "Gujarat", 
  "Rajasthan", "Delhi", "Telangana", "Andhra Pradesh"
];

const VendorComparison = () => {
  const { t } = useTranslation();
  const [searchQuery, setSearchQuery] = useState("");
  const [selectedState, setSelectedState] = useState("All States");
  const [sortBy, setSortBy] = useState("rating");

  const filteredVendors = vendors
    .filter((vendor) => {
      const matchesSearch = vendor.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
        vendor.location.toLowerCase().includes(searchQuery.toLowerCase());
      const matchesState = selectedState === "All States" || vendor.location.includes(selectedState);
      return matchesSearch && matchesState;
    })
    .sort((a, b) => {
      if (sortBy === "rating") return b.rating - a.rating;
      if (sortBy === "reviews") return b.reviews - a.reviews;
      return 0;
    });

  return (
    <div className="min-h-screen bg-background">
      <Navbar />
      
      <main className="pt-20">
        {/* Hero */}
        <section className="py-12 md:py-16 gradient-hero">
          <div className="container mx-auto px-4">
            <div className="max-w-3xl mx-auto text-center text-primary-foreground">
              <h1 className="font-display text-3xl md:text-5xl font-bold mb-4">
                {t("vendors.title")}
              </h1>
              <p className="text-lg text-primary-foreground/80 mb-8">
                {t("vendors.subtitle")}
              </p>

              {/* Search Bar */}
              <div className="flex flex-col md:flex-row gap-4 max-w-2xl mx-auto">
                <div className="relative flex-1">
                  <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
                  <Input
                    placeholder={t("vendors.searchPlaceholder")}
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    className="pl-12 h-12 bg-white/95 border-0 text-foreground"
                  />
                </div>
                <Select value={selectedState} onValueChange={setSelectedState}>
                  <SelectTrigger className="w-full md:w-48 h-12 bg-white border-0 text-foreground">
                    <div className="flex items-center gap-2">
                      <MapPin className="w-4 h-4 text-muted-foreground" />
                      <SelectValue placeholder={t("vendors.selectState")} />
                    </div>
                  </SelectTrigger>
                  <SelectContent className="bg-white border border-border shadow-lg z-50">
                    {states.map((state) => (
                      <SelectItem key={state} value={state} className="text-foreground hover:bg-muted cursor-pointer">
                        {state === "All States" ? t("vendors.allStates") : state}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              </div>
            </div>
          </div>
        </section>

        {/* Filters & Results */}
        <section className="py-8 md:py-12">
          <div className="container mx-auto px-4">
            {/* Toolbar */}
            <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4 mb-8">
              <div className="flex items-center gap-2">
                <span className="text-muted-foreground">
                  {t("vendors.showing")} <span className="font-semibold text-foreground">{filteredVendors.length}</span> {t("vendors.vendorsText")}
                </span>
              </div>
              <div className="flex items-center gap-4">
                <div className="flex items-center gap-2">
                  <SlidersHorizontal className="w-4 h-4 text-muted-foreground" />
                  <span className="text-sm text-muted-foreground">{t("vendors.sortBy")}</span>
                  <Select value={sortBy} onValueChange={setSortBy}>
                    <SelectTrigger className="w-32 h-9">
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="rating">{t("vendors.rating")}</SelectItem>
                      <SelectItem value="reviews">{t("vendors.reviews")}</SelectItem>
                    </SelectContent>
                  </Select>
                </div>
              </div>
            </div>

            {/* Vendor Cards */}
            <div className="grid gap-6">
              {filteredVendors.map((vendor) => (
                <div 
                  key={vendor.id}
                  className="bg-card rounded-2xl shadow-card border border-border overflow-hidden hover:shadow-elevated transition-all duration-300"
                >
                  <div className="flex flex-col lg:flex-row">
                    {/* Image */}
                    <div className="lg:w-72 h-48 lg:h-auto relative">
                      <img 
                        src={vendor.image} 
                        alt={vendor.name}
                        className="w-full h-full object-cover"
                      />
                      {vendor.premium && (
                        <div className="absolute top-3 left-3">
                          <Badge className="bg-accent text-accent-foreground">
                            <Award className="w-3 h-3 mr-1" />
                            {t("vendors.premium")}
                          </Badge>
                        </div>
                      )}
                    </div>

                    {/* Content */}
                    <div className="flex-1 p-6">
                      <div className="flex flex-col md:flex-row md:items-start justify-between gap-4 mb-4">
                        <div>
                          <div className="flex items-center gap-2 mb-1">
                            <h3 className="font-display text-xl font-bold text-foreground">
                              {vendor.name}
                            </h3>
                            {vendor.verified && (
                              <CheckCircle2 className="w-5 h-5 text-solar-green" />
                            )}
                          </div>
                          <div className="flex items-center gap-4 text-sm text-muted-foreground">
                            <span className="flex items-center gap-1">
                              <MapPin className="w-4 h-4" />
                              {vendor.location}
                            </span>
                            <span>{vendor.experience} {t("vendors.experience")}</span>
                            <span>{vendor.installations} {t("vendors.installations")}</span>
                          </div>
                        </div>
                        <div className="flex items-center gap-2">
                          <div className="flex items-center gap-1 px-3 py-1.5 rounded-lg bg-solar-cyan/10">
                            <Star className="w-5 h-5 fill-solar-cyan text-solar-cyan" />
                            <span className="font-bold text-foreground">{vendor.rating}</span>
                            <span className="text-sm text-muted-foreground">({vendor.reviews})</span>
                          </div>
                        </div>
                      </div>

                      {/* Details Grid */}
                      <div className="grid md:grid-cols-2 gap-4 mb-4">
                        <div>
                          <p className="text-sm text-muted-foreground mb-1">{t("vendors.warranty")}</p>
                          <p className="font-medium text-foreground">{vendor.warranty}</p>
                        </div>
                        <div>
                          <p className="text-sm text-muted-foreground mb-1">{t("vendors.responseTime")}</p>
                          <p className="font-medium text-foreground flex items-center gap-1">
                            <Clock className="w-4 h-4 text-solar-green" />
                            {vendor.responseTime}
                          </p>
                        </div>
                      </div>

                      {/* Brands & Services */}
                      <div className="flex flex-wrap gap-2 mb-4">
                        {vendor.brands.map((brand) => (
                          <Badge key={brand} variant="secondary" className="text-xs">
                            {brand}
                          </Badge>
                        ))}
                      </div>

                      {/* Services */}
                      <div className="flex flex-wrap gap-2 mb-4">
                        {vendor.services.map((service) => (
                          <span key={service} className="text-xs text-muted-foreground flex items-center gap-1">
                            <Zap className="w-3 h-3" />
                            {service}
                          </span>
                        ))}
                      </div>

                      {/* Actions */}
                      <div className="flex flex-col sm:flex-row gap-3">
                        <Button variant="gradient" className="flex-1">
                          {t("vendors.getQuote")}
                          <ArrowRight className="w-4 h-4" />
                        </Button>
                        <Button variant="outline" className="flex-1">
                          <Phone className="w-4 h-4" />
                          {t("vendors.contactVendor")}
                        </Button>
                        <Button variant="ghost">
                          {t("vendors.viewProfile")}
                        </Button>
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* CTA */}
        <section className="py-12 bg-secondary/30">
          <div className="container mx-auto px-4 text-center">
            <h2 className="font-display text-2xl md:text-3xl font-bold text-foreground mb-4">
              {t("vendors.vendorCta")}
            </h2>
            <p className="text-muted-foreground mb-6 max-w-xl mx-auto">
              {t("vendors.vendorCtaDesc")}
            </p>
            <Link to="/vendor/register">
              <Button variant="default" size="lg">
                <Shield className="w-5 h-5" />
                {t("vendors.registerVendor")}
              </Button>
            </Link>
          </div>
        </section>
      </main>

      <Footer />
    </div>
  );
};

export default VendorComparison;
