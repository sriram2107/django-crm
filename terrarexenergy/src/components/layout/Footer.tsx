import { Link } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { Sun, Mail, Phone, MapPin, Facebook, Twitter, Linkedin, Instagram } from "lucide-react";

const socialLinks = [
  { icon: Facebook, href: "#" },
  { icon: Twitter, href: "#" },
  { icon: Linkedin, href: "#" },
  { icon: Instagram, href: "#" },
];

export function Footer() {
  const { t } = useTranslation();

  const footerLinks = {
    platform: [
      { name: t("footer.solarCalculator"), path: "/calculator" },
      { name: t("footer.compareVendors"), path: "/vendors" },
      { name: t("footer.educationCenter"), path: "/learn" },
      { name: t("footer.getQuote"), path: "/register" },
    ],
    vendors: [
      { name: t("footer.becomeVendor"), path: "/vendor/register" },
      { name: t("footer.vendorLogin"), path: "/vendor/login" },
      { name: t("footer.partnerBenefits"), path: "/learn" },
      { name: t("footer.pricing"), path: "/vendors" },
    ],
    resources: [
      { name: t("footer.solarGuide"), path: "/learn" },
      { name: t("footer.faqs"), path: "/learn#faq" },
      { name: t("footer.govtSubsidies"), path: "/learn#subsidies" },
      { name: t("footer.maintenanceTips"), path: "/learn#maintenance" },
    ],
  };

  return (
    <footer className="bg-foreground text-primary-foreground">
      <div className="container mx-auto px-4 py-16">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-6 gap-8">
          {/* Brand Column */}
          <div className="lg:col-span-2">
            <Link to="/" className="flex items-center gap-2 mb-4">
              <img src="/logo.png" alt="SolarMarket Logo" className="w-28 h-auto" />
              {/* <div className="w-10 h-10 rounded-xl gradient-solar flex items-center justify-center">
                <Sun className="w-6 h-6 text-accent-foreground" />
              </div>
              <span className="font-display font-bold text-xl">
                Solar<span className="text-solar-gold">Market</span>
              </span> */}
            </Link>
            <p className="text-primary-foreground/70 text-sm mb-6 max-w-xs">
              {t("footer.tagline")}
            </p>
            <div className="flex items-center gap-4">
              {socialLinks.map((social, index) => (
                <a
                  key={index}
                  href={social.href}
                  className="w-10 h-10 rounded-lg bg-primary-foreground/10 flex items-center justify-center hover:bg-primary-foreground/20 transition-colors"
                >
                  <social.icon className="w-5 h-5" />
                </a>
              ))}
            </div>
          </div>

          {/* Links Columns */}
          <div>
            <h4 className="font-display font-semibold mb-4">{t("footer.platform")}</h4>
            <ul className="space-y-3">
              {footerLinks.platform.map((link) => (
                <li key={link.path}>
                  <Link
                    to={link.path}
                    className="text-sm text-primary-foreground/70 hover:text-primary-foreground transition-colors"
                  >
                    {link.name}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h4 className="font-display font-semibold mb-4">{t("footer.forVendors")}</h4>
            <ul className="space-y-3">
              {footerLinks.vendors.map((link) => (
                <li key={link.path}>
                  <Link
                    to={link.path}
                    className="text-sm text-primary-foreground/70 hover:text-primary-foreground transition-colors"
                  >
                    {link.name}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h4 className="font-display font-semibold mb-4">{t("footer.resources")}</h4>
            <ul className="space-y-3">
              {footerLinks.resources.map((link) => (
                <li key={link.path}>
                  <Link
                    to={link.path}
                    className="text-sm text-primary-foreground/70 hover:text-primary-foreground transition-colors"
                  >
                    {link.name}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h4 className="font-display font-semibold mb-4">{t("footer.contact")}</h4>
            <ul className="space-y-3">
              <li className="flex items-center gap-2 text-sm text-primary-foreground/70">
                <Mail className="w-4 h-4" />
                hello@solarmarket.in
              </li>
              <li className="flex items-center gap-2 text-sm text-primary-foreground/70">
                <Phone className="w-4 h-4" />
                1800-123-4567
              </li>
              <li className="flex items-start gap-2 text-sm text-primary-foreground/70">
                <MapPin className="w-4 h-4 mt-0.5" />
                <span>Mumbai, Maharashtra, India</span>
              </li>
            </ul>
          </div>
        </div>

        <div className="mt-12 pt-8 border-t border-primary-foreground/10 flex flex-col md:flex-row justify-between items-center gap-4">
          <p className="text-sm text-primary-foreground/50">
            {t("footer.copyright")}
          </p>
          <div className="flex items-center gap-6">
            <Link to="/privacy" className="text-sm text-primary-foreground/50 hover:text-primary-foreground/70 transition-colors">
              {t("footer.privacyPolicy")}
            </Link>
            <Link to="/terms" className="text-sm text-primary-foreground/50 hover:text-primary-foreground/70 transition-colors">
              {t("footer.termsOfService")}
            </Link>
          </div>
        </div>
      </div>
    </footer>
  );
}
