import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { Navbar } from "@/components/layout/Navbar";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Checkbox } from "@/components/ui/checkbox";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import {
  Sun, Building2, User, Phone, Mail, MapPin, FileText, ArrowRight, ArrowLeft,
  CheckCircle2, Upload, Shield, Briefcase, Globe, Award, Banknote, Settings, IndianRupee
} from "lucide-react";
import { toast } from "sonner";

// API Configuration
const API_BASE_URL = "http://localhost:8000"; // Updated to match Django backend

type Step = 1 | 2 | 3 | 4 | 5 | 6;

const states = [
  "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
  "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand", "Karnataka",
  "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya", "Mizoram",
  "Nagaland", "Odisha", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu",
  "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand", "West Bengal", "Delhi"
];

const entityTypes = [
  "Proprietorship",
  "Partnership",
  "LLP",
  "Private Limited",
  "Public Limited"
];

const vendorRoles = [
  { id: "oem", label: "OEM / Manufacturer" },
  { id: "distributor", label: "Authorized Distributor" },
  { id: "epc", label: "EPC / Installer" },
  { id: "service", label: "Service Provider (O&M / AMC)" },
  { id: "consultant", label: "Consultant" },
  { id: "financier", label: "Financier" },
  { id: "insurance", label: "Insurance Partner" },
];

const capabilities = [
  { id: "residential", label: "Residential (≤10 kW)" },
  { id: "commercial", label: "Commercial (10–100 kW)" },
  { id: "industrial", label: "Industrial (100 kW+)" },
  { id: "ground", label: "Ground-mounted" },
  { id: "rooftop", label: "Rooftop" },
];

const products = [
  { id: "panels", label: "Solar Panels" },
  { id: "inverters", label: "Inverters" },
  { id: "batteries", label: "Batteries" },
  { id: "structures", label: "Mounting Structures" },
  { id: "systems", label: "Complete Systems" },
  { id: "ev", label: "EV Chargers" },
  { id: "bos", label: "BOS Components" },
];

const servicesOptions = [
  { id: "installation", label: "Installation" },
  { id: "amc", label: "AMC / O&M" },
  { id: "netmetering", label: "Net Metering Support" },
  { id: "discom", label: "DISCOM Approvals" },
  { id: "audit", label: "Structural Audit" },
  { id: "monitoring", label: "Monitoring" },
];

const pricingModels = [
  "Fixed Price",
  "Location-based",
  "System-size Based"
];

const paymentTerms = [
  "100% Advance",
  "50% Advance + 50% on Delivery",
  "Milestone-based",
  "Post-installation"
];

const VendorRegister = () => {
  const navigate = useNavigate();
  const [step, setStep] = useState<Step>(1);
  const [mobileOtpSent, setMobileOtpSent] = useState(false);
  const [mobileOtp, setMobileOtp] = useState("");
  const [emailOtpSent, setEmailOtpSent] = useState(false);
  const [emailOtp, setEmailOtp] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);

  const [data, setData] = useState({
    // Step 1 - Entity Details
    legalName: "",
    tradeName: "",
    entityType: "",
    yearOfIncorporation: "",
    pan: "",
    gstin: "",
    cin: "",
    // Registered Address
    regAddress1: "",
    regAddress2: "",
    regCity: "",
    regDistrict: "",
    regState: "",
    regPincode: "",
    regCountry: "India",
    // Operating Address
    sameAsRegistered: true,
    opAddress1: "",
    opAddress2: "",
    opCity: "",
    opDistrict: "",
    opState: "",
    opPincode: "",
    
    // Step 2 - Signatory
    signatoryName: "",
    signatoryDesignation: "",
    signatoryMobile: "",
    signatoryMobileVerified: false,
    signatoryEmail: "",
    signatoryEmailVerified: false,
    signatoryPan: "",
    signatoryAadhaar: "",
    
    // Step 3 - Capabilities & Experience
    roles: [] as string[],
    capabilities: [] as string[],
    openAccess: false,
    products: [] as string[],
    servicesOffered: [] as string[],
    statesCovered: [] as string[],
    districtsCovered: "",
    urbanRuralBoth: "both",
    
    // Step 4 - Certifications & Experience
    mnreNumber: "",
    discomEmpanelment: false,
    discomNames: "",
    electricalLicense: "",
    isoCertifications: "",
    yearsExperience: "",
    totalCapacity: "",
    projectsCompleted: "",
    largestProjectSize: "",
    keyClients: "",
    governmentProjects: false,
    
    // Step 5 - Commercial & Pricing
    pricingModel: "",
    installationIncluded: true,
    avgInstallationDays: "",
    paymentTerms: "",
    advancePercent: "",
    
    // Step 6 - Bank & Compliance
    bankAccountName: "",
    bankName: "",
    bankBranch: "",
    accountNumber: "",
    ifsc: "",
    
    // Declarations
    gstCompliance: false,
    productAuthenticity: false,
    safetyCompliance: false,
    dataConsent: false,
    termsAccepted: false,
    
    // Platform Integration
    inverterApiAvailable: false,
    monitoringApp: "",
    willingToIntegrate: false,
  });

  const updateData = (key: string, value: any) => {
    setData((prev) => ({ ...prev, [key]: value }));
  };

  const toggleArrayItem = (key: string, item: string) => {
    setData((prev) => {
      const arr = prev[key as keyof typeof prev] as string[];
      if (arr.includes(item)) {
        return { ...prev, [key]: arr.filter((i) => i !== item) };
      }
      return { ...prev, [key]: [...arr, item] };
    });
  };

  const handleSendMobileOtp = () => {
    if (!data.signatoryMobile.trim() || data.signatoryMobile.length < 10) {
      toast.error("Please enter valid mobile number");
      return;
    }
    setMobileOtpSent(true);
    toast.success("OTP sent to mobile (demo)");
  };

  const handleVerifyMobileOtp = () => {
    if (mobileOtp.length !== 6) {
      toast.error("Please enter 6-digit OTP");
      return;
    }
    updateData("signatoryMobileVerified", true);
    toast.success("Mobile verified!");
  };

  const handleSendEmailOtp = () => {
    if (!data.signatoryEmail.trim() || !data.signatoryEmail.includes("@")) {
      toast.error("Please enter valid email");
      return;
    }
    setEmailOtpSent(true);
    toast.success("OTP sent to email (demo)");
  };

  const handleVerifyEmailOtp = () => {
    if (emailOtp.length !== 6) {
      toast.error("Please enter 6-digit OTP");
      return;
    }
    updateData("signatoryEmailVerified", true);
    toast.success("Email verified!");
  };

  const validateStep = (s: Step): boolean => {
    if (s === 1) {
      if (!data.legalName || !data.entityType || !data.pan || !data.regAddress1 || !data.regCity || !data.regState || !data.regPincode) {
        toast.error("Please fill all required fields");
        return false;
      }
    }
    if (s === 2) {
      if (!data.signatoryName || !data.signatoryDesignation || !data.signatoryMobileVerified || !data.signatoryEmailVerified) {
        toast.error("Please complete signatory details and verification");
        return false;
      }
    }
    if (s === 3) {
      if (data.roles.length === 0) {
        toast.error("Please select at least one primary role");
        return false;
      }
      if (data.statesCovered.length === 0) {
        toast.error("Please select at least one state for coverage");
        return false;
      }
    }
    return true;
  };

  const nextStep = () => {
    if (validateStep(step)) {
      setStep((prev) => Math.min(prev + 1, 6) as Step);
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  };

  const prevStep = () => {
    setStep((prev) => Math.max(prev - 1, 1) as Step);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleSubmit = async () => {
    if (!data.gstCompliance || !data.productAuthenticity || !data.safetyCompliance || !data.dataConsent || !data.termsAccepted) {
      toast.error("Please accept all required declarations");
      return;
    }

    setIsSubmitting(true);

    try {
      // Auto-generate username and password from mobile number
      const username = `vendor_${data.signatoryMobile}`;
      const password = `VPass@${data.signatoryMobile}`;
      
      // Map frontend state to API format (matching VendorRegistrationSerializer)
      const apiData = {
        // Authentication (auto-generated from mobile)
        username: username,
        password: password,
        confirm_password: password,
        
        // ✅ REQUIRED FIELDS (matching SolarVendor model exactly)
        legal_entity_name: data.legalName,
        entity_type: convertEntityType(data.entityType),
        
        // ✅ REQUIRED Signatory Fields (model uses signatory_full_name NOT signatory_name)
        signatory_full_name: data.signatoryName,  // Model field is signatory_full_name
        signatory_designation: data.signatoryDesignation,
        signatory_mobile: data.signatoryMobile,
        signatory_email: data.signatoryEmail,
        
        // ✅ REQUIRED Address Fields (model uses reg_* and op_* prefix)
        reg_address_line1: data.regAddress1,
        reg_city: data.regCity,
        reg_state: data.regState,
        reg_pin_code: data.regPincode,
        
        // Operating address (use same as registered if checkbox is checked)
        op_address_line1: data.sameAsRegistered ? data.regAddress1 : data.opAddress1,
        op_city: data.sameAsRegistered ? data.regCity : data.opCity,
        op_state: data.sameAsRegistered ? data.regState : data.opState,
        op_pin_code: data.sameAsRegistered ? data.regPincode : data.opPincode,
        
        // ✅ REQUIRED PAN
        pan_number: data.pan ? data.pan.toUpperCase() : undefined,
        
        // Optional - Entity Details
        trade_brand_name: data.tradeName || undefined,
        year_of_incorporation: data.yearOfIncorporation ? parseInt(data.yearOfIncorporation) : undefined,
        gstin: data.gstin || undefined,
        
        // Optional - Address Line 2
        reg_address_line2: data.regAddress2 || undefined,
        op_address_line2: data.sameAsRegistered ? data.regAddress2 : data.opAddress2 || undefined,
        reg_district: data.regDistrict || undefined,
        op_district: data.sameAsRegistered ? data.regDistrict : data.opDistrict || undefined,
        
        // Optional - Signatory
        signatory_pan: data.signatoryPan || undefined,
        
        // Optional - Business Details (multi-select converted to comma-separated strings)
        primary_roles: data.roles.length > 0 ? data.roles.map(convertRole).join(',') : undefined,
        secondary_capabilities: data.capabilities.length > 0 ? data.capabilities.map(convertCapability).join(',') : undefined,
        products_offered: data.products.length > 0 ? data.products.map(convertProduct).join(',') : undefined,
        services_offered: data.servicesOffered.length > 0 ? data.servicesOffered.map(convertService).join(',') : undefined,
        states_covered: data.statesCovered.length > 0 ? data.statesCovered.map(convertState).join(',') : undefined,
        districts_cities_covered: data.districtsCovered || undefined,
        coverage_type: data.urbanRuralBoth || 'both',
        
        // Optional - Certifications & Experience
        mnre_registration: data.mnreNumber || undefined,
        electrical_contractor_license: data.electricalLicense || undefined,
        years_of_experience: data.yearsExperience ? parseInt(data.yearsExperience) : undefined,
        total_installed_capacity: data.totalCapacity ? parseFloat(data.totalCapacity) : undefined,
        projects_completed: data.projectsCompleted ? parseInt(data.projectsCompleted) : undefined,
        
        // Optional - Commercial
        pricing_model: convertPricingModel(data.pricingModel),
        payment_terms: convertPaymentTerms(data.paymentTerms),
        
        // Optional - Banking
        bank_account_holder: data.bankAccountName || undefined,
        bank_name: data.bankName || undefined,
        bank_account_number: data.accountNumber || undefined,
        bank_ifsc: data.ifsc || undefined,
        
        // Compliance (required)
        gst_compliance: data.gstCompliance,
        authentic_products: data.productAuthenticity,
        safety_standards: data.safetyCompliance,
        data_sharing_consent: data.dataConsent,
        terms_accepted: data.termsAccepted,
      };

      // ⚠️ DEBUG: Log the payload to see what's being sent
      console.log("=== VENDOR REGISTRATION PAYLOAD ===");
      console.log("Sending vendor data:", JSON.stringify(apiData, null, 2));
      console.log("===================================");

      // Make API call
      const response = await fetch(`${API_BASE_URL}/api/v1/auth/register/vendor/`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Accept": "application/json",
        },
        body: JSON.stringify(apiData),
      });

      console.log("Response status:", response.status);
      
      // Check if response is JSON
      const contentType = response.headers.get("content-type");
      if (!contentType || !contentType.includes("application/json")) {
        const textResponse = await response.text();
        console.error("Non-JSON response:", textResponse);
        throw new Error("Server returned HTML instead of JSON. Please check if the backend is running correctly.");
      }

      const result = await response.json();
      console.log("Response data:", result);

      if (response.ok) {
        // Save tokens to localStorage
        localStorage.setItem("access_token", result.access);
        localStorage.setItem("refresh_token", result.refresh);
        localStorage.setItem("vendor_id", result.vendor_id);
        localStorage.setItem("user_id", result.user_id);
        localStorage.setItem("user_type", "solar_vendor");

        toast.success("Registration submitted successfully! Awaiting verification.");
        toast.info("You can now log in using OTP on your registered mobile number.", { duration: 6000 });
        
        // Redirect to vendor dashboard
        setTimeout(() => {
          navigate("/");
        }, 3000);
      } else {
        // Handle validation errors
        console.error("API Error:", result);
        if (result.username) {
          toast.error(result.username[0]);
        } else if (result.password) {
          toast.error(result.password[0]);
        } else if (result.signatory_mobile) {
          toast.error(result.signatory_mobile[0]);
        } else if (result.signatory_email) {
          toast.error(result.signatory_email[0]);
        } else if (result.detail) {
          toast.error(result.detail);
        } else if (result.error) {
          toast.error(result.error);
        } else {
          toast.error("Registration failed. Please check your details and try again.");
        }
      }
    } catch (error) {
      console.error("Registration error:", error);
      if (error instanceof TypeError && error.message.includes("Failed to fetch")) {
        toast.error(
          "Cannot connect to backend server. Please ensure Django is running on " + API_BASE_URL,
          { duration: 7000 }
        );
      } else if (error instanceof Error) {
        toast.error(error.message, { duration: 7000 });
      } else {
        toast.error("Network error. Please check your connection and try again.");
      }
    } finally {
      setIsSubmitting(false);
    }
  };

  // Helper functions to convert frontend values to backend format
  const convertEntityType = (type: string): string => {
    const mapping: { [key: string]: string } = {
      "Proprietorship": "sole_proprietorship",
      "Partnership": "partnership",
      "LLP": "llp",
      "Private Limited": "private_limited",
      "Public Limited": "public_limited",
    };
    return mapping[type] || type.toLowerCase().replace(/ /g, '_');
  };

  const convertRole = (role: string): string => {
    const mapping: { [key: string]: string } = {
      "oem": "oem_manufacturer",
      "distributor": "authorized_distributor",
      "epc": "epc_installer",
      "service": "service_provider",
      "consultant": "consultant",
      "financier": "financier",
      "insurance": "insurance_partner",
    };
    return mapping[role] || role;
  };

  const convertCapability = (cap: string): string => {
    const mapping: { [key: string]: string } = {
      "residential": "residential_10kw",
      "commercial": "commercial_10_100kw",
      "industrial": "industrial_100kw_plus",
      "ground": "ground_mounted",
      "rooftop": "rooftop",
    };
    return mapping[cap] || cap;
  };

  const convertProduct = (product: string): string => {
    const mapping: { [key: string]: string } = {
      "panels": "solar_panels",
      "inverters": "inverters",
      "batteries": "batteries",
      "structures": "mounting_structures",
      "systems": "complete_systems",
      "ev": "ev_chargers",
      "bos": "bos_components",
    };
    return mapping[product] || product;
  };

  const convertService = (service: string): string => {
    const mapping: { [key: string]: string } = {
      "installation": "installation",
      "amc": "amc_om",
      "netmetering": "net_metering_support",
      "discom": "discom_approvals",
      "audit": "structural_audit",
      "monitoring": "monitoring",
    };
    return mapping[service] || service;
  };

  const convertState = (state: string): string => {
    return state.toLowerCase().replace(/ /g, '_');
  };

  const convertPricingModel = (model: string): string => {
    const mapping: { [key: string]: string } = {
      "Fixed Price": "fixed_price",
      "Location-based": "location_based",
      "System-size Based": "system_size_based",
    };
    return mapping[model] || '';
  };

  const convertPaymentTerms = (terms: string): string => {
    const mapping: { [key: string]: string } = {
      "100% Advance": "100_advance",
      "50% Advance + 50% on Delivery": "50_50",
      "Milestone-based": "milestone_based",
      "Post-installation": "post_installation",
    };
    return mapping[terms] || '';
  };

  const stepLabels = [
    { icon: Building2, label: "Entity" },
    { icon: User, label: "Signatory" },
    { icon: Briefcase, label: "Capabilities" },
    { icon: Award, label: "Certifications" },
    { icon: IndianRupee, label: "Commercial" },
    { icon: Shield, label: "Compliance" }
  ];

  return (
    <div className="min-h-screen bg-background">
      <Navbar />

      <main className="pt-20">
        <div className="container mx-auto px-4 py-8">
          <div className="max-w-4xl mx-auto">
            {/* Header */}
            <div className="text-center mb-6">
              <div className="w-14 h-14 rounded-2xl gradient-solar flex items-center justify-center mx-auto mb-3 shadow-card">
                <Building2 className="w-7 h-7 text-accent-foreground" />
              </div>
              <h1 className="font-display text-2xl font-bold text-foreground">
                Vendor Registration
              </h1>
              <p className="text-muted-foreground text-sm mt-1">
                Join India's leading solar marketplace
              </p>
            </div>

            {/* Progress Steps */}
            <div className="flex items-center justify-center gap-1 mb-6 overflow-x-auto pb-2">
              {stepLabels.map((item, idx) => {
                const Icon = item.icon;
                const isActive = step === idx + 1;
                const isCompleted = step > idx + 1;
                return (
                  <div key={idx} className="flex items-center">
                    <div className={`flex items-center gap-1.5 px-2 py-1 rounded-full transition-colors ${isActive ? "bg-primary/10" : ""}`}>
                      <div className={`w-7 h-7 rounded-full flex items-center justify-center text-xs font-medium shrink-0 ${isCompleted ? "bg-primary text-primary-foreground" : isActive ? "bg-primary text-primary-foreground" : "bg-muted text-muted-foreground"}`}>
                        {isCompleted ? <CheckCircle2 className="w-4 h-4" /> : <Icon className="w-3.5 h-3.5" />}
                      </div>
                      <span className={`text-xs font-medium hidden md:inline whitespace-nowrap ${isActive ? "text-primary" : "text-muted-foreground"}`}>{item.label}</span>
                    </div>
                    {idx < 5 && <div className="w-4 h-0.5 bg-muted mx-1" />}
                  </div>
                );
              })}
            </div>

            {/* Form Card */}
            <div className="bg-card rounded-2xl shadow-card border border-border p-5 md:p-8">
              
              {/* Step 1: Entity & Legal Details */}
              {step === 1 && (
                <div className="space-y-5">
                  <div className="flex items-center gap-2 text-lg font-semibold text-foreground border-b pb-3">
                    <Building2 className="w-5 h-5 text-primary" />
                    Entity & Legal Details
                  </div>

                  {/* OTP Verification Notice */}
                  {/* <div className="p-4 bg-blue-50 dark:bg-blue-950/20 rounded-xl border border-blue-200 dark:border-blue-800">
                    <div className="flex items-start gap-3">
                      <Shield className="w-5 h-5 text-blue-600 dark:text-blue-400 mt-0.5" />
                      <div>
                        <h3 className="font-medium text-blue-900 dark:text-blue-100 mb-1">
                          OTP Verification Required
                        </h3>
                        <p className="text-sm text-blue-700 dark:text-blue-300">
                          You'll need to verify your mobile number and email with OTP during registration. Future logins will also use OTP verification for enhanced security.
                        </p>
                      </div>
                    </div>
                  </div> */}

                  <div className="grid md:grid-cols-2 gap-4">
                    <div>
                      <Label>Legal Entity Name <span className="text-destructive">*</span></Label>
                      <Input className="mt-1.5" value={data.legalName} onChange={(e) => updateData("legalName", e.target.value)} placeholder="As per registration" />
                    </div>
                    <div>
                      <Label>Trade / Brand Name</Label>
                      <Input className="mt-1.5" value={data.tradeName} onChange={(e) => updateData("tradeName", e.target.value)} placeholder="Optional" />
                    </div>
                  </div>

                  <div className="grid md:grid-cols-3 gap-4">
                    <div>
                      <Label>Entity Type <span className="text-destructive">*</span></Label>
                      <Select value={data.entityType} onValueChange={(v) => updateData("entityType", v)}>
                        <SelectTrigger className="mt-1.5"><SelectValue placeholder="Select type" /></SelectTrigger>
                        <SelectContent>
                          {entityTypes.map((t) => <SelectItem key={t} value={t}>{t}</SelectItem>)}
                        </SelectContent>
                      </Select>
                    </div>
                    <div>
                      <Label>Year of Incorporation</Label>
                      <Input className="mt-1.5" type="number" value={data.yearOfIncorporation} onChange={(e) => updateData("yearOfIncorporation", e.target.value)} placeholder="e.g., 2015" />
                    </div>
                    <div>
                      <Label>PAN Number <span className="text-destructive">*</span></Label>
                      <Input className="mt-1.5" value={data.pan} onChange={(e) => updateData("pan", e.target.value.toUpperCase())} placeholder="AAAAA0000A" maxLength={10} />
                    </div>
                  </div>

                  <div className="grid md:grid-cols-3 gap-4">
                    <div>
                      <Label>GSTIN</Label>
                      <Input className="mt-1.5" value={data.gstin} onChange={(e) => updateData("gstin", e.target.value.toUpperCase())} placeholder="22AAAAA0000A1Z5" maxLength={15} />
                    </div>
                    <div className="md:col-span-2">
                      <Label>CIN / LLPIN (if applicable)</Label>
                      <Input className="mt-1.5" value={data.cin} onChange={(e) => updateData("cin", e.target.value.toUpperCase())} placeholder="For LLP / Companies" />
                    </div>
                  </div>

                  {/* Registered Address */}
                  <div className="border-t pt-4">
                    <h3 className="font-medium text-foreground mb-3 flex items-center gap-2">
                      <MapPin className="w-4 h-4 text-primary" />
                      Registered Address
                    </h3>
                    <div className="grid md:grid-cols-2 gap-4">
                      <div className="md:col-span-2">
                        <Label>Address Line 1 <span className="text-destructive">*</span></Label>
                        <Input className="mt-1.5" value={data.regAddress1} onChange={(e) => updateData("regAddress1", e.target.value)} placeholder="Street address" />
                      </div>
                      <div className="md:col-span-2">
                        <Label>Address Line 2</Label>
                        <Input className="mt-1.5" value={data.regAddress2} onChange={(e) => updateData("regAddress2", e.target.value)} placeholder="Building, floor, landmark" />
                      </div>
                      <div>
                        <Label>City <span className="text-destructive">*</span></Label>
                        <Input className="mt-1.5" value={data.regCity} onChange={(e) => updateData("regCity", e.target.value)} />
                      </div>
                      <div>
                        <Label>District</Label>
                        <Input className="mt-1.5" value={data.regDistrict} onChange={(e) => updateData("regDistrict", e.target.value)} />
                      </div>
                      <div>
                        <Label>State <span className="text-destructive">*</span></Label>
                        <Select value={data.regState} onValueChange={(v) => updateData("regState", v)}>
                          <SelectTrigger className="mt-1.5"><SelectValue placeholder="Select state" /></SelectTrigger>
                          <SelectContent>
                            {states.map((s) => <SelectItem key={s} value={s}>{s}</SelectItem>)}
                          </SelectContent>
                        </Select>
                      </div>
                      <div>
                        <Label>PIN Code <span className="text-destructive">*</span></Label>
                        <Input className="mt-1.5" value={data.regPincode} onChange={(e) => updateData("regPincode", e.target.value.replace(/\D/g, ""))} maxLength={6} />
                      </div>
                    </div>
                  </div>

                  {/* Operating Address */}
                  <div className="border-t pt-4">
                    <div className="flex items-center justify-between mb-3">
                      <h3 className="font-medium text-foreground flex items-center gap-2">
                        <MapPin className="w-4 h-4 text-primary" />
                        Operating Address
                      </h3>
                      <div className="flex items-center gap-2">
                        <Checkbox id="sameAddr" checked={data.sameAsRegistered} onCheckedChange={(c) => updateData("sameAsRegistered", c)} />
                        <Label htmlFor="sameAddr" className="text-sm cursor-pointer">Same as Registered</Label>
                      </div>
                    </div>
                    
                    {!data.sameAsRegistered && (
                      <div className="grid md:grid-cols-2 gap-4">
                        <div className="md:col-span-2">
                          <Label>Address Line 1</Label>
                          <Input className="mt-1.5" value={data.opAddress1} onChange={(e) => updateData("opAddress1", e.target.value)} />
                        </div>
                        <div className="md:col-span-2">
                          <Label>Address Line 2</Label>
                          <Input className="mt-1.5" value={data.opAddress2} onChange={(e) => updateData("opAddress2", e.target.value)} />
                        </div>
                        <div>
                          <Label>City</Label>
                          <Input className="mt-1.5" value={data.opCity} onChange={(e) => updateData("opCity", e.target.value)} />
                        </div>
                        <div>
                          <Label>District</Label>
                          <Input className="mt-1.5" value={data.opDistrict} onChange={(e) => updateData("opDistrict", e.target.value)} />
                        </div>
                        <div>
                          <Label>State</Label>
                          <Select value={data.opState} onValueChange={(v) => updateData("opState", v)}>
                            <SelectTrigger className="mt-1.5"><SelectValue placeholder="Select state" /></SelectTrigger>
                            <SelectContent>
                              {states.map((s) => <SelectItem key={s} value={s}>{s}</SelectItem>)}
                            </SelectContent>
                          </Select>
                        </div>
                        <div>
                          <Label>PIN Code</Label>
                          <Input className="mt-1.5" value={data.opPincode} onChange={(e) => updateData("opPincode", e.target.value.replace(/\D/g, ""))} maxLength={6} />
                        </div>
                      </div>
                    )}
                  </div>

                  <Button variant="gradient" className="w-full" size="lg" onClick={nextStep}>
                    Continue <ArrowRight className="w-4 h-4 ml-2" />
                  </Button>
                </div>
              )}

              {/* Step 2: Authorized Signatory */}
              {step === 2 && (
                <div className="space-y-5">
                  <div className="flex items-center gap-2 border-b pb-3">
                    <button onClick={prevStep} className="text-muted-foreground hover:text-foreground transition-colors"><ArrowLeft className="w-5 h-5" /></button>
                    <div className="flex items-center gap-2 text-lg font-semibold text-foreground">
                      <User className="w-5 h-5 text-primary" />
                      Authorized Signatory Details
                    </div>
                  </div>

                  <div className="grid md:grid-cols-2 gap-4">
                    <div>
                      <Label>Full Name <span className="text-destructive">*</span></Label>
                      <Input className="mt-1.5" value={data.signatoryName} onChange={(e) => updateData("signatoryName", e.target.value)} placeholder="As per ID proof" />
                    </div>
                    <div>
                      <Label>Designation <span className="text-destructive">*</span></Label>
                      <Input className="mt-1.5" value={data.signatoryDesignation} onChange={(e) => updateData("signatoryDesignation", e.target.value)} placeholder="e.g., Director, Partner" />
                    </div>
                  </div>

                  {/* Mobile with OTP */}
                  <div>
                    <Label>Mobile Number <span className="text-destructive">*</span> (OTP Verified)</Label>
                    <div className="flex gap-2 mt-1.5">
                      <div className="relative flex-1">
                        <Phone className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
                        <Input className="pl-10" value={data.signatoryMobile} onChange={(e) => updateData("signatoryMobile", e.target.value.replace(/\D/g, "").slice(0, 10))} disabled={data.signatoryMobileVerified} placeholder="10-digit mobile" />
                      </div>
                      {!data.signatoryMobileVerified && !mobileOtpSent && (
                        <Button variant="outline" onClick={handleSendMobileOtp}>Send OTP</Button>
                      )}
                      {data.signatoryMobileVerified && <CheckCircle2 className="w-6 h-6 text-green-600 self-center" />}
                    </div>
                    {mobileOtpSent && !data.signatoryMobileVerified && (
                      <div className="flex gap-2 mt-2">
                        <Input placeholder="Enter 6-digit OTP" value={mobileOtp} onChange={(e) => setMobileOtp(e.target.value.replace(/\D/g, "").slice(0, 6))} className="flex-1" />
                        <Button onClick={handleVerifyMobileOtp}>Verify</Button>
                      </div>
                    )}
                  </div>

                  {/* Email with OTP */}
                  <div>
                    <Label>Email ID <span className="text-destructive">*</span> (OTP Verified)</Label>
                    <div className="flex gap-2 mt-1.5">
                      <div className="relative flex-1">
                        <Mail className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
                        <Input className="pl-10" type="email" value={data.signatoryEmail} onChange={(e) => updateData("signatoryEmail", e.target.value)} disabled={data.signatoryEmailVerified} placeholder="business@email.com" />
                      </div>
                      {!data.signatoryEmailVerified && !emailOtpSent && data.signatoryEmail && (
                        <Button variant="outline" onClick={handleSendEmailOtp}>Send OTP</Button>
                      )}
                      {data.signatoryEmailVerified && <CheckCircle2 className="w-6 h-6 text-green-600 self-center" />}
                    </div>
                    {emailOtpSent && !data.signatoryEmailVerified && (
                      <div className="flex gap-2 mt-2">
                        <Input placeholder="Enter 6-digit OTP" value={emailOtp} onChange={(e) => setEmailOtp(e.target.value.replace(/\D/g, "").slice(0, 6))} className="flex-1" />
                        <Button onClick={handleVerifyEmailOtp}>Verify</Button>
                      </div>
                    )}
                  </div>

                  <div className="grid md:grid-cols-2 gap-4">
                    <div>
                      <Label>PAN (Optional)</Label>
                      <Input className="mt-1.5" value={data.signatoryPan} onChange={(e) => updateData("signatoryPan", e.target.value.toUpperCase())} placeholder="Personal PAN" maxLength={10} />
                    </div>
                    <div>
                      <Label>Aadhaar (Optional - Masked)</Label>
                      <Input className="mt-1.5" value={data.signatoryAadhaar} onChange={(e) => updateData("signatoryAadhaar", e.target.value.replace(/\D/g, "").slice(0, 4))} placeholder="Last 4 digits only" maxLength={4} />
                    </div>
                  </div>

                  <Button variant="gradient" className="w-full" size="lg" onClick={nextStep}>
                    Continue <ArrowRight className="w-4 h-4 ml-2" />
                  </Button>
                </div>
              )}

              {/* Step 3: Category, Capabilities & Service Geography */}
              {step === 3 && (
                <div className="space-y-5">
                  <div className="flex items-center gap-2 border-b pb-3">
                    <button onClick={prevStep} className="text-muted-foreground hover:text-foreground transition-colors"><ArrowLeft className="w-5 h-5" /></button>
                    <div className="flex items-center gap-2 text-lg font-semibold text-foreground">
                      <Briefcase className="w-5 h-5 text-primary" />
                      Category, Capabilities & Coverage
                    </div>
                  </div>

                  {/* Primary Roles */}
                  <div>
                    <Label className="mb-2 block">Primary Role(s) <span className="text-destructive">*</span> <span className="text-muted-foreground text-xs">(Multi-select)</span></Label>
                    <div className="grid sm:grid-cols-2 gap-2">
                      {vendorRoles.map((role) => (
                        <div
                          key={role.id}
                          onClick={() => toggleArrayItem("roles", role.id)}
                          className={`p-3 rounded-lg border cursor-pointer transition-colors ${data.roles.includes(role.id) ? "border-primary bg-primary/5" : "border-border hover:border-primary/50"}`}
                        >
                          <div className="flex items-center gap-2">
                            <Checkbox checked={data.roles.includes(role.id)} />
                            <span className="text-sm">{role.label}</span>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>

                  {/* Secondary Capabilities */}
                  <div>
                    <Label className="mb-2 block">Secondary Capabilities</Label>
                    <div className="flex flex-wrap gap-2">
                      {capabilities.map((cap) => (
                        <div
                          key={cap.id}
                          onClick={() => toggleArrayItem("capabilities", cap.id)}
                          className={`px-3 py-1.5 rounded-full border cursor-pointer text-sm transition-colors ${data.capabilities.includes(cap.id) ? "border-primary bg-primary text-primary-foreground" : "border-border hover:border-primary/50"}`}
                        >
                          {cap.label}
                        </div>
                      ))}
                    </div>
                    <div className="flex items-center gap-2 mt-3">
                      <Checkbox id="openAccess" checked={data.openAccess} onCheckedChange={(c) => updateData("openAccess", c)} />
                      <Label htmlFor="openAccess" className="text-sm cursor-pointer">Open Access Projects (Yes)</Label>
                    </div>
                  </div>

                  {/* Products */}
                  <div>
                    <Label className="mb-2 block">Products You'll Upload</Label>
                    <div className="flex flex-wrap gap-2">
                      {products.map((p) => (
                        <div
                          key={p.id}
                          onClick={() => toggleArrayItem("products", p.id)}
                          className={`px-3 py-1.5 rounded-full border cursor-pointer text-sm transition-colors ${data.products.includes(p.id) ? "border-primary bg-primary text-primary-foreground" : "border-border hover:border-primary/50"}`}
                        >
                          {p.label}
                        </div>
                      ))}
                    </div>
                  </div>

                  {/* Services */}
                  <div>
                    <Label className="mb-2 block">Services Offered</Label>
                    <div className="flex flex-wrap gap-2">
                      {servicesOptions.map((s) => (
                        <div
                          key={s.id}
                          onClick={() => toggleArrayItem("servicesOffered", s.id)}
                          className={`px-3 py-1.5 rounded-full border cursor-pointer text-sm transition-colors ${data.servicesOffered.includes(s.id) ? "border-primary bg-primary text-primary-foreground" : "border-border hover:border-primary/50"}`}
                        >
                          {s.label}
                        </div>
                      ))}
                    </div>
                  </div>

                  {/* Service Geography */}
                  <div className="border-t pt-4">
                    <h3 className="font-medium text-foreground mb-3 flex items-center gap-2">
                      <Globe className="w-4 h-4 text-primary" />
                      Service Geography
                    </h3>
                    <div>
                      <Label className="mb-2 block">States Covered <span className="text-destructive">*</span> <span className="text-muted-foreground text-xs">(Multi-select)</span></Label>
                      <div className="flex flex-wrap gap-1.5 max-h-40 overflow-y-auto p-2 border rounded-lg bg-muted/30">
                        {states.map((state) => (
                          <div
                            key={state}
                            onClick={() => toggleArrayItem("statesCovered", state)}
                            className={`px-2.5 py-1 rounded-full border cursor-pointer text-xs transition-colors ${data.statesCovered.includes(state) ? "border-primary bg-primary text-primary-foreground" : "border-border bg-background hover:border-primary/50"}`}
                          >
                            {state}
                          </div>
                        ))}
                      </div>
                    </div>
                    <div className="grid md:grid-cols-2 gap-4 mt-4">
                      <div>
                        <Label>Districts / Cities Covered</Label>
                        <Input className="mt-1.5" value={data.districtsCovered} onChange={(e) => updateData("districtsCovered", e.target.value)} placeholder="e.g., Mumbai, Pune, Thane" />
                      </div>
                      <div>
                        <Label>Coverage Type</Label>
                        <Select value={data.urbanRuralBoth} onValueChange={(v) => updateData("urbanRuralBoth", v)}>
                          <SelectTrigger className="mt-1.5"><SelectValue /></SelectTrigger>
                          <SelectContent>
                            <SelectItem value="urban_only">Urban Only</SelectItem>
                            <SelectItem value="rural_only">Rural Only</SelectItem>
                            <SelectItem value="both">Both Urban & Rural</SelectItem>
                          </SelectContent>
                        </Select>
                      </div>
                    </div>
                  </div>

                  <Button variant="gradient" className="w-full" size="lg" onClick={nextStep}>
                    Continue <ArrowRight className="w-4 h-4 ml-2" />
                  </Button>
                </div>
              )}

              {/* Step 4: Certifications & Experience */}
              {step === 4 && (
                <div className="space-y-5">
                  <div className="flex items-center gap-2 border-b pb-3">
                    <button onClick={prevStep} className="text-muted-foreground hover:text-foreground transition-colors"><ArrowLeft className="w-5 h-5" /></button>
                    <div className="flex items-center gap-2 text-lg font-semibold text-foreground">
                      <Award className="w-5 h-5 text-primary" />
                      Certifications & Experience
                    </div>
                  </div>

                  {/* Certifications */}
                  <div className="grid md:grid-cols-2 gap-4">
                    <div>
                      <Label>MNRE Registration Number</Label>
                      <Input className="mt-1.5" value={data.mnreNumber} onChange={(e) => updateData("mnreNumber", e.target.value)} placeholder="If applicable" />
                    </div>
                    <div>
                      <Label>Electrical Contractor License</Label>
                      <Input className="mt-1.5" value={data.electricalLicense} onChange={(e) => updateData("electricalLicense", e.target.value)} placeholder="License number" />
                    </div>
                  </div>

                  <div>
                    <div className="flex items-center gap-2 mb-2">
                      <Checkbox id="discom" checked={data.discomEmpanelment} onCheckedChange={(c) => updateData("discomEmpanelment", c)} />
                      <Label htmlFor="discom" className="cursor-pointer">DISCOM Empanelment</Label>
                    </div>
                    {data.discomEmpanelment && (
                      <Input value={data.discomNames} onChange={(e) => updateData("discomNames", e.target.value)} placeholder="Enter DISCOM name(s)" className="mt-1.5" />
                    )}
                  </div>

                  <div>
                    <Label>ISO Certifications (if any)</Label>
                    <Input className="mt-1.5" value={data.isoCertifications} onChange={(e) => updateData("isoCertifications", e.target.value)} placeholder="e.g., ISO 9001, ISO 14001" />
                  </div>

                  <div className="border p-3 rounded-lg bg-muted/30">
                    <Label className="flex items-center gap-2 mb-2">
                      <Upload className="w-4 h-4" />
                      OEM Authorization Letters
                    </Label>
                    <div className="border-2 border-dashed border-border rounded-lg p-4 text-center cursor-pointer hover:border-primary/50 transition-colors">
                      <p className="text-sm text-muted-foreground">Click to upload PDF files</p>
                      <p className="text-xs text-muted-foreground mt-1">Max 5MB per file</p>
                    </div>
                  </div>

                  {/* Experience & Track Record */}
                  <div className="border-t pt-4">
                    <h3 className="font-medium text-foreground mb-3">Experience & Track Record</h3>
                    <div className="grid md:grid-cols-2 gap-4">
                      <div>
                        <Label>Years of Experience in Solar</Label>
                        <Input className="mt-1.5" type="number" value={data.yearsExperience} onChange={(e) => updateData("yearsExperience", e.target.value)} placeholder="e.g., 5" />
                      </div>
                      <div>
                        <Label>Total Installed Capacity</Label>
                        <div className="relative mt-1.5">
                          <Input value={data.totalCapacity} onChange={(e) => updateData("totalCapacity", e.target.value)} placeholder="e.g., 500" />
                          <span className="absolute right-3 top-1/2 -translate-y-1/2 text-sm text-muted-foreground">kW</span>
                        </div>
                      </div>
                      <div>
                        <Label>Number of Projects Completed</Label>
                        <Input className="mt-1.5" type="number" value={data.projectsCompleted} onChange={(e) => updateData("projectsCompleted", e.target.value)} placeholder="e.g., 50" />
                      </div>
                      <div>
                        <Label>Largest Project Size Executed</Label>
                        <div className="relative mt-1.5">
                          <Input value={data.largestProjectSize} onChange={(e) => updateData("largestProjectSize", e.target.value)} placeholder="e.g., 100" />
                          <span className="absolute right-3 top-1/2 -translate-y-1/2 text-sm text-muted-foreground">kW</span>
                        </div>
                      </div>
                    </div>
                    <div className="mt-4">
                      <Label>Key Client Names (Optional)</Label>
                      <Input className="mt-1.5" value={data.keyClients} onChange={(e) => updateData("keyClients", e.target.value)} placeholder="e.g., Tata Power, Adani Solar" />
                    </div>
                    <div className="flex items-center gap-2 mt-3">
                      <Checkbox id="govProjects" checked={data.governmentProjects} onCheckedChange={(c) => updateData("governmentProjects", c)} />
                      <Label htmlFor="govProjects" className="cursor-pointer text-sm">Government Projects Executed</Label>
                    </div>
                  </div>

                  <Button variant="gradient" className="w-full" size="lg" onClick={nextStep}>
                    Continue <ArrowRight className="w-4 h-4 ml-2" />
                  </Button>
                </div>
              )}

              {/* Step 5: Commercial & Pricing */}
              {step === 5 && (
                <div className="space-y-5">
                  <div className="flex items-center gap-2 border-b pb-3">
                    <button onClick={prevStep} className="text-muted-foreground hover:text-foreground transition-colors"><ArrowLeft className="w-5 h-5" /></button>
                    <div className="flex items-center gap-2 text-lg font-semibold text-foreground">
                      <IndianRupee className="w-5 h-5 text-primary" />
                      Commercial & Pricing Preferences
                    </div>
                  </div>

                  <div className="grid md:grid-cols-2 gap-4">
                    <div>
                      <Label>Pricing Model</Label>
                      <Select value={data.pricingModel} onValueChange={(v) => updateData("pricingModel", v)}>
                        <SelectTrigger className="mt-1.5"><SelectValue placeholder="Select model" /></SelectTrigger>
                        <SelectContent>
                          {pricingModels.map((p) => <SelectItem key={p} value={p}>{p}</SelectItem>)}
                        </SelectContent>
                      </Select>
                    </div>
                    <div>
                      <Label>Payment Terms Preferred</Label>
                      <Select value={data.paymentTerms} onValueChange={(v) => updateData("paymentTerms", v)}>
                        <SelectTrigger className="mt-1.5"><SelectValue placeholder="Select terms" /></SelectTrigger>
                        <SelectContent>
                          {paymentTerms.map((p) => <SelectItem key={p} value={p}>{p}</SelectItem>)}
                        </SelectContent>
                      </Select>
                    </div>
                  </div>

                  <div className="flex items-center gap-2">
                    <Checkbox id="installIncluded" checked={data.installationIncluded} onCheckedChange={(c) => updateData("installationIncluded", c)} />
                    <Label htmlFor="installIncluded" className="cursor-pointer">Installation Included by Default</Label>
                  </div>

                  <div className="grid md:grid-cols-2 gap-4">
                    <div>
                      <Label>Average Installation Timeline</Label>
                      <div className="relative mt-1.5">
                        <Input type="number" value={data.avgInstallationDays} onChange={(e) => updateData("avgInstallationDays", e.target.value)} placeholder="e.g., 7" />
                        <span className="absolute right-3 top-1/2 -translate-y-1/2 text-sm text-muted-foreground">days</span>
                      </div>
                    </div>
                    <div>
                      <Label>Advance Percentage</Label>
                      <div className="relative mt-1.5">
                        <Input type="number" value={data.advancePercent} onChange={(e) => updateData("advancePercent", e.target.value)} placeholder="e.g., 50" />
                        <span className="absolute right-3 top-1/2 -translate-y-1/2 text-sm text-muted-foreground">%</span>
                      </div>
                    </div>
                  </div>

                  <Button variant="gradient" className="w-full" size="lg" onClick={nextStep}>
                    Continue <ArrowRight className="w-4 h-4 ml-2" />
                  </Button>
                </div>
              )}

              {/* Step 6: Bank, Compliance & Platform Integration */}
              {step === 6 && (
                <div className="space-y-5">
                  <div className="flex items-center gap-2 border-b pb-3">
                    <button onClick={prevStep} className="text-muted-foreground hover:text-foreground transition-colors"><ArrowLeft className="w-5 h-5" /></button>
                    <div className="flex items-center gap-2 text-lg font-semibold text-foreground">
                      <Shield className="w-5 h-5 text-primary" />
                      Bank Details & Compliance
                    </div>
                  </div>

                  {/* Bank Details */}
                  <div className="p-4 bg-muted/30 rounded-xl">
                    <h3 className="font-medium mb-3 flex items-center gap-2">
                      <Banknote className="w-4 h-4 text-primary" />
                      Bank Account Details (For Payouts)
                    </h3>
                    <div className="grid md:grid-cols-2 gap-4">
                      <div>
                        <Label>Account Holder Name</Label>
                        <Input className="mt-1.5" value={data.bankAccountName} onChange={(e) => updateData("bankAccountName", e.target.value)} />
                      </div>
                      <div>
                        <Label>Bank Name</Label>
                        <Input className="mt-1.5" value={data.bankName} onChange={(e) => updateData("bankName", e.target.value)} />
                      </div>
                      <div>
                        <Label>Branch</Label>
                        <Input className="mt-1.5" value={data.bankBranch} onChange={(e) => updateData("bankBranch", e.target.value)} />
                      </div>
                      <div>
                        <Label>Account Number</Label>
                        <Input className="mt-1.5" type="password" value={data.accountNumber} onChange={(e) => updateData("accountNumber", e.target.value)} />
                      </div>
                      <div>
                        <Label>IFSC Code</Label>
                        <Input className="mt-1.5" value={data.ifsc} onChange={(e) => updateData("ifsc", e.target.value.toUpperCase())} maxLength={11} />
                      </div>
                    </div>
                    <div className="border p-3 rounded-lg mt-4 bg-background">
                      <Label className="flex items-center gap-2 mb-2">
                        <Upload className="w-4 h-4" />
                        Cancelled Cheque
                      </Label>
                      <div className="border-2 border-dashed border-border rounded-lg p-3 text-center cursor-pointer hover:border-primary/50 transition-colors">
                        <p className="text-sm text-muted-foreground">Upload cancelled cheque image/PDF</p>
                      </div>
                    </div>
                  </div>

                  {/* Compliance Declarations */}
                  <div className="border-t pt-4">
                    <h3 className="font-medium mb-3">Compliance Declarations <span className="text-destructive">*</span></h3>
                    <div className="space-y-3">
                      <div className="flex items-start gap-3">
                        <Checkbox id="gst" checked={data.gstCompliance} onCheckedChange={(c) => updateData("gstCompliance", c)} />
                        <Label htmlFor="gst" className="text-sm cursor-pointer leading-relaxed">I declare GST compliance for all transactions on this platform</Label>
                      </div>
                      <div className="flex items-start gap-3">
                        <Checkbox id="auth" checked={data.productAuthenticity} onCheckedChange={(c) => updateData("productAuthenticity", c)} />
                        <Label htmlFor="auth" className="text-sm cursor-pointer leading-relaxed">I confirm all products listed are authentic and properly certified</Label>
                      </div>
                      <div className="flex items-start gap-3">
                        <Checkbox id="safety" checked={data.safetyCompliance} onCheckedChange={(c) => updateData("safetyCompliance", c)} />
                        <Label htmlFor="safety" className="text-sm cursor-pointer leading-relaxed">I comply with all installation safety standards and regulations</Label>
                      </div>
                      <div className="flex items-start gap-3">
                        <Checkbox id="consent" checked={data.dataConsent} onCheckedChange={(c) => updateData("dataConsent", c)} />
                        <Label htmlFor="consent" className="text-sm cursor-pointer leading-relaxed">I consent to data sharing as per platform privacy policy</Label>
                      </div>
                      <div className="flex items-start gap-3">
                        <Checkbox id="terms" checked={data.termsAccepted} onCheckedChange={(c) => updateData("termsAccepted", c)} />
                        <Label htmlFor="terms" className="text-sm cursor-pointer leading-relaxed">
                          I accept the <Link to="/terms" className="text-primary hover:underline">Terms of Service</Link> and <Link to="/vendor-terms" className="text-primary hover:underline">Vendor Guidelines</Link>
                        </Label>
                      </div>
                    </div>
                  </div>

                  {/* Platform Integration */}
                  <div className="border-t pt-4">
                    <h3 className="font-medium mb-3 flex items-center gap-2">
                      <Settings className="w-4 h-4 text-primary" />
                      Platform Integration Readiness <span className="text-muted-foreground text-xs">(Optional)</span>
                    </h3>
                    <div className="space-y-3">
                      <div className="flex items-center gap-2">
                        <Checkbox id="api" checked={data.inverterApiAvailable} onCheckedChange={(c) => updateData("inverterApiAvailable", c)} />
                        <Label htmlFor="api" className="text-sm cursor-pointer">Inverter Data API Available</Label>
                      </div>
                      <div>
                        <Label>Monitoring App Used</Label>
                        <Input className="mt-1.5" value={data.monitoringApp} onChange={(e) => updateData("monitoringApp", e.target.value)} placeholder="e.g., Growatt, Solis, Fronius" />
                      </div>
                      <div className="flex items-center gap-2">
                        <Checkbox id="integrate" checked={data.willingToIntegrate} onCheckedChange={(c) => updateData("willingToIntegrate", c)} />
                        <Label htmlFor="integrate" className="text-sm cursor-pointer">Willing to Integrate with Solar Coin Platform</Label>
                      </div>
                    </div>
                  </div>

                  <Button 
                    variant="gradient" 
                    className="w-full" 
                    size="lg" 
                    onClick={handleSubmit}
                    disabled={isSubmitting}
                  >
                    {isSubmitting ? "Submitting..." : "Submit for Approval"}
                    {!isSubmitting && <ArrowRight className="w-4 h-4 ml-2" />}
                  </Button>

                  <p className="text-center text-sm text-muted-foreground">
                    Vendor accounts require verification (1-2 business days)
                  </p>
                </div>
              )}

              <div className="mt-6 text-center text-sm text-muted-foreground">
                Already registered?{" "}
                <Link to="/login" className="text-primary font-medium hover:underline">Sign in</Link>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
};

export default VendorRegister;