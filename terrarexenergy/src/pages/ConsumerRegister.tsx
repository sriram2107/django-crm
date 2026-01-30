import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { Navbar } from "@/components/layout/Navbar";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group";
import { Sun, Phone, Mail, User, ArrowRight, ArrowLeft, CheckCircle2, Upload, FileText } from "lucide-react";
import { toast } from "sonner";

// API Configuration - Matches Django urls.py configuration
// API is at /api/v1/ (without language prefix)
// Admin panel is at /en/456-admin/ (with language prefix)
// NOTE: Change this to your deployed backend URL in production
const API_BASE_URL = "http://localhost:8000"; // Force localhost:8000 for Django

type Step = 1 | 2;

interface ConsumerData {
  fullName: string;
  mobile: string;
  mobileVerified: boolean;
  email: string;
  emailVerified: boolean;
  accountType: "individual" | "business";
  // Step 2
  electricityBill: File | null;
  caNumber: string;
  connectionType: "residential" | "commercial" | "industrial";
  monthlyBillAmount: string;
  monthlyUnitsConsumed: string;
  state: string;
}

const ConsumerRegister = () => {
  const navigate = useNavigate();
  const [step, setStep] = useState<Step>(1);
  const [mobileOtpSent, setMobileOtpSent] = useState(false);
  const [mobileOtp, setMobileOtp] = useState("");
  const [emailOtpSent, setEmailOtpSent] = useState(false);
  const [emailOtp, setEmailOtp] = useState("");
  const [billUploadOption, setBillUploadOption] = useState<"upload" | "ca">("upload");
  const [isSubmitting, setIsSubmitting] = useState(false);

  const [data, setData] = useState<ConsumerData>({
    fullName: "",
    mobile: "",
    mobileVerified: false,
    email: "",
    emailVerified: false,
    accountType: "individual",
    electricityBill: null,
    caNumber: "",
    connectionType: "residential",
    monthlyBillAmount: "",
    monthlyUnitsConsumed: "",
    state: "",
  });

   const handleSendMobileOtp = () => {
    if (!data.mobile.trim()) {
      toast.error("Please enter your mobile number");
      return;
    }
    setMobileOtpSent(true);
    toast.success("OTP sent to your mobile (demo)");
  };

  const handleVerifyMobileOtp = () => {
    if (mobileOtp.length !== 6) {
      toast.error("Please enter a valid 6-digit OTP");
      return;
    }
    setData((prev) => ({ ...prev, mobileVerified: true }));
    toast.success("Mobile number verified!");
  };

  const handleSendEmailOtp = () => {
    if (!data.email.trim()) {
      toast.error("Please enter your email");
      return;
    }
    setEmailOtpSent(true);
    toast.success("OTP sent to your email (demo)");
  };

  const handleVerifyEmailOtp = () => {
    if (emailOtp.length !== 6) {
      toast.error("Please enter a valid 6-digit OTP");
      return;
    }
    setData((prev) => ({ ...prev, emailVerified: true }));
    toast.success("Email verified!");
  };


  const handleStep1Submit = () => {
    // Validation
    if (!data.fullName.trim()) {
      toast.error("Please enter your full name");
      return;
    }
    if (!data.mobile.trim()) {
      toast.error("Please enter your mobile number");
      return;
    }
    if (!data.mobileVerified) {
      toast.error("Please verify your mobile number");
      return;
    }
    setStep(2);
  };

  const handleFinalSubmit = async () => {
    setIsSubmitting(true);

    try {
      // Auto-generate username and password from mobile number
      const username = `user_${data.mobile}`;
      const password = `Pass@${data.mobile}`;

      // Prepare the data for API
      const apiData = {
        username: username,
        password: password,
        confirm_password: password,
        full_name: data.fullName,
        mobile_number: data.mobile,
        email: data.email || "",
        account_type: data.accountType,
        connection_type: data.connectionType,
        monthly_bill_amount: data.monthlyBillAmount ? parseFloat(data.monthlyBillAmount) : undefined,
        monthly_units_consumed: data.monthlyUnitsConsumed ? parseFloat(data.monthlyUnitsConsumed) : undefined,
        state: data.state || undefined,
      };

      console.log("Sending to API:", apiData);
      console.log("API URL:", `${API_BASE_URL}/api/v1/auth/register/user/`);

      // Make API call to register user
      const response = await fetch(`${API_BASE_URL}/api/v1/auth/register/user/`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Accept": "application/json",
        },
        body: JSON.stringify(apiData),
      });

      console.log("Response status:", response.status);
      console.log("Response headers:", response.headers);

      // Check if response is JSON
      const contentType = response.headers.get("content-type");
      if (!contentType || !contentType.includes("application/json")) {
        console.error("Response is not JSON. Content-Type:", contentType);
        const textResponse = await response.text();
        console.error("Response body:", textResponse);
        
        throw new Error(
          `Server returned HTML instead of JSON. This usually means:\n` +
          `1. The API endpoint doesn't exist at ${API_BASE_URL}/api/v1/auth/register/user/\n` +
          `2. Check if the endpoint is defined in crm/api_urls.py\n` +
          `3. Django is serving an error page instead of API response\n\n` +
          `Please verify your Django API configuration.`
        );
      }

      const result = await response.json();
      console.log("Response data:", result);

      if (response.ok) {
        // Save tokens to localStorage
        localStorage.setItem("access_token", result.access);
        localStorage.setItem("refresh_token", result.refresh);
        localStorage.setItem("user_id", result.user_id);
        localStorage.setItem("user_type", "solar_user");
        
        // Show success with credentials
        toast.success("Account created successfully!");
        toast.info(`Username: ${username}`, { duration: 5000 });
        toast.info(`Password: ${password}`, { duration: 5000 });
        
        setTimeout(() => navigate("/dashboard"), 2000);
      } else {
        console.error("API Error:", result);
        const errorMessages = Object.entries(result)
          .map(([key, value]) => `${key}: ${Array.isArray(value) ? value.join(", ") : value}`)
          .join("\n");
        toast.error(errorMessages || "Registration failed. Please try again.");
      }
    } catch (error) {
      console.error("Detailed error:", error);
      if (error instanceof Error) {
        toast.error(error.message);
      } else {
        toast.error("An error occurred during registration");
      }
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      if (file.size > 5 * 1024 * 1024) {
        toast.error("File size must be less than 5MB");
        return;
      }
      setData((prev) => ({ ...prev, electricityBill: file }));
      toast.success("Bill uploaded successfully");
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-background via-background to-primary/5">
      <Navbar />
      {/* FIXED: Added pt-20 sm:pt-24 to prevent navbar overlap */}
      <main className="container mx-auto px-4 pt-20 sm:pt-24 pb-12">
        {/* FIXED: Changed flex-col to proper responsive layout */}
        <div className="flex flex-col items-center justify-center min-h-[calc(100vh-8rem)]">
          {/* FIXED: Adjusted max-width for better responsiveness */}
          <div className="w-full max-w-2xl">
            {/* Header */}
            <div className="text-center mb-8">
              <div className="inline-flex items-center gap-2 mb-4 text-primary">
                <Sun className="w-10 h-10" />
              </div>
              <h1 className="text-3xl sm:text-4xl font-bold text-foreground mb-2">
                Join Solar Coin
              </h1>
              <p className="text-muted-foreground text-sm sm:text-base">
                Start your solar journey today
              </p>
            </div>

            {/* Progress Steps */}
            <div className="flex items-center justify-center gap-3 mb-8">
              <div className={`flex items-center gap-2 px-4 py-2 rounded-full transition-colors ${
                step === 1 ? "bg-primary text-primary-foreground" : "bg-muted text-muted-foreground"
              }`}>
                <div className={`w-6 h-6 rounded-full flex items-center justify-center text-sm font-medium ${
                  step === 1 ? "bg-primary-foreground text-primary" : "bg-background"
                }`}>
                  1
                </div>
                <span className="text-sm font-medium hidden sm:inline">Basic Info</span>
              </div>
              <div className="w-8 sm:w-12 h-0.5 bg-border"></div>
              <div className={`flex items-center gap-2 px-4 py-2 rounded-full transition-colors ${
                step === 2 ? "bg-primary text-primary-foreground" : "bg-muted text-muted-foreground"
              }`}>
                <div className={`w-6 h-6 rounded-full flex items-center justify-center text-sm font-medium ${
                  step === 2 ? "bg-primary-foreground text-primary" : "bg-background"
                }`}>
                  2
                </div>
                <span className="text-sm font-medium hidden sm:inline">Details</span>
              </div>
            </div>

            {/* Form Card - FIXED: Better spacing and responsive padding */}
            <div className="bg-card rounded-2xl shadow-xl border border-border p-6 sm:p-8">
              {step === 1 && (
                <div className="space-y-6">
                  <h2 className="text-xl font-semibold text-foreground mb-4">Personal Information</h2>

                  {/* Full Name */}
                  <div>
                    <Label htmlFor="fullName">Full Name *</Label>
                    <div className="relative mt-2">
                      <User className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
                      <Input
                        id="fullName"
                        placeholder="Enter your full name"
                        className="pl-10"
                        value={data.fullName}
                        onChange={(e) => setData((prev) => ({ ...prev, fullName: e.target.value }))}
                      />
                    </div>
                  </div>

                  {/* Mobile Number with OTP */}
                  <div>
                    <Label htmlFor="mobile">Mobile Number *</Label>
                    <div className="flex gap-2 mt-2">
                      <div className="relative flex-1">
                        <Phone className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
                        <Input
                          id="mobile"
                          type="tel"
                          placeholder="+91 98765 43210"
                          className="pl-11"
                          value={data.mobile}
                          onChange={(e) => setData((prev) => ({ ...prev, mobile: e.target.value }))}
                          disabled={data.mobileVerified}
                        />
                      </div>
                      {!data.mobileVerified && !mobileOtpSent && (
                        <Button type="button" variant="outline" onClick={handleSendMobileOtp}>
                          Send OTP
                        </Button>
                      )}
                      {data.mobileVerified && (
                        <div className="flex items-center text-solar-green">
                          <CheckCircle2 className="w-5 h-5" />
                        </div>
                      )}
                    </div>
                    {mobileOtpSent && !data.mobileVerified && (
                      <div className="flex gap-2 mt-2">
                        <Input
                          placeholder="Enter 6-digit OTP"
                          value={mobileOtp}
                          onChange={(e) => setMobileOtp(e.target.value.replace(/\D/g, "").slice(0, 6))}
                          className="flex-1"
                        />
                        <Button type="button" onClick={handleVerifyMobileOtp}>Verify</Button>
                      </div>
                    )}
                  </div>

                  {/* Email (Optional) with OTP */}
                  <div>
                    <Label htmlFor="email">Email ID (Optional)</Label>
                    <div className="flex gap-2 mt-2">
                      <div className="relative flex-1">
                        <Mail className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
                        <Input
                          id="email"
                          type="email"
                          placeholder="you@example.com"
                          className="pl-11"
                          value={data.email}
                          onChange={(e) => setData((prev) => ({ ...prev, email: e.target.value }))}
                          disabled={data.emailVerified}
                        />
                      </div>
                      {data.email && !data.emailVerified && !emailOtpSent && (
                        <Button type="button" variant="outline" onClick={handleSendEmailOtp}>
                          Verify
                        </Button>
                      )}
                      {data.emailVerified && (
                        <div className="flex items-center text-solar-green">
                          <CheckCircle2 className="w-5 h-5" />
                        </div>
                      )}
                    </div>
                    {emailOtpSent && !data.emailVerified && (
                      <div className="flex gap-2 mt-2">
                        <Input
                          placeholder="Enter 6-digit OTP"
                          value={emailOtp}
                          onChange={(e) => setEmailOtp(e.target.value.replace(/\D/g, "").slice(0, 6))}
                          className="flex-1"
                        />
                        <Button type="button" onClick={handleVerifyEmailOtp}>Verify</Button>
                      </div>
                    )}
                  </div>

                  {/* Account Type */}
                  <div>
                    <Label>Account Type *</Label>
                    <RadioGroup
                      value={data.accountType}
                      onValueChange={(value: "individual" | "business") =>
                        setData((prev) => ({ ...prev, accountType: value }))
                      }
                      className="flex gap-4 mt-3"
                    >
                      <div className="flex items-center space-x-2">
                        <RadioGroupItem value="individual" id="individual" />
                        <Label htmlFor="individual" className="cursor-pointer">Individual</Label>
                      </div>
                      <div className="flex items-center space-x-2">
                        <RadioGroupItem value="business" id="business" />
                        <Label htmlFor="business" className="cursor-pointer">Business</Label>
                      </div>
                    </RadioGroup>
                  </div>

                  <Button variant="gradient" className="w-full" size="lg" onClick={handleStep1Submit}>
                    Continue
                    <ArrowRight className="w-4 h-4" />
                  </Button>
                </div>
              )}

              {step === 2 && (
                <div className="space-y-6">
                  <div className="flex items-center gap-2 mb-4">
                    <button
                      onClick={() => setStep(1)}
                      className="text-muted-foreground hover:text-foreground transition-colors"
                    >
                      <ArrowLeft className="w-5 h-5" />
                    </button>
                    <h2 className="text-lg font-semibold text-foreground">Electricity Details (Optional)</h2>
                  </div>

                  <p className="text-sm text-muted-foreground">
                    Help us give you accurate solar recommendations by providing your electricity details.
                  </p>

                  {/* Option Selector */}
                  <RadioGroup
                    value={billUploadOption}
                    onValueChange={(val: "upload" | "ca") => setBillUploadOption(val)}
                    className="space-y-3"
                  >
                    <div
                      className={`p-4 rounded-xl border-2 transition-colors cursor-pointer ${
                        billUploadOption === "upload" ? "border-primary bg-primary/5" : "border-border"
                      }`}
                      onClick={() => setBillUploadOption("upload")}
                    >
                      <div className="flex items-start gap-3">
                        <RadioGroupItem value="upload" id="upload" className="mt-1" />
                        <div className="flex-1">
                          <Label htmlFor="upload" className="cursor-pointer font-medium">
                            Upload Latest Electricity Bill
                          </Label>
                          <p className="text-sm text-muted-foreground mt-1">
                            Recommended for accurate system sizing
                          </p>
                        </div>
                        <Upload className="w-5 h-5 text-muted-foreground" />
                      </div>
                    </div>

                    <div
                      className={`p-4 rounded-xl border-2 transition-colors cursor-pointer ${
                        billUploadOption === "ca" ? "border-primary bg-primary/5" : "border-border"
                      }`}
                      onClick={() => setBillUploadOption("ca")}
                    >
                      <div className="flex items-start gap-3">
                        <RadioGroupItem value="ca" id="ca" className="mt-1" />
                        <div className="flex-1">
                          <Label htmlFor="ca" className="cursor-pointer font-medium">
                            Enter CA / Consumer Number
                          </Label>
                          <p className="text-sm text-muted-foreground mt-1">
                            Auto-fetch DISCOM details
                          </p>
                        </div>
                        <FileText className="w-5 h-5 text-muted-foreground" />
                      </div>
                    </div>
                  </RadioGroup>

                  {/* Conditional Inputs */}
                  {billUploadOption === "upload" && (
                    <div className="space-y-4">
                      <Label>Upload Electricity Bill (PDF/Image)</Label>
                      <div className="border-2 border-dashed border-border rounded-xl p-8 text-center hover:border-primary transition-colors">
                        <input
                          type="file"
                          accept=".pdf,.jpg,.jpeg,.png"
                          onChange={handleFileChange}
                          className="hidden"
                          id="bill-upload"
                        />
                        <label htmlFor="bill-upload" className="cursor-pointer">
                          <Upload className="w-10 h-10 text-muted-foreground mx-auto mb-3" />
                          {data.electricityBill ? (
                            <p className="text-sm text-solar-green font-medium">
                              {data.electricityBill.name}
                            </p>
                          ) : (
                            <>
                              <p className="text-sm font-medium text-foreground">
                                Click to upload or drag and drop
                              </p>
                              <p className="text-xs text-muted-foreground mt-1">
                                PDF, JPG, PNG up to 5MB
                              </p>
                            </>
                          )}
                        </label>
                      </div>
                    </div>
                  )}

                  {billUploadOption === "ca" && (
                    <div>
                      <Label htmlFor="caNumber">CA / Consumer Number</Label>
                      <Input
                        id="caNumber"
                        placeholder="Enter your CA number"
                        className="mt-2"
                        value={data.caNumber}
                        onChange={(e) => setData((prev) => ({ ...prev, caNumber: e.target.value }))}
                      />
                      <p className="text-xs text-muted-foreground mt-2">
                        Found on your electricity bill
                      </p>
                    </div>
                  )}

                  <div className="flex gap-3">
                    <Button 
                      variant="outline" 
                      className="flex-1" 
                      onClick={handleFinalSubmit}
                      disabled={isSubmitting}
                    >
                      Skip for Now
                    </Button>
                    <Button 
                      variant="gradient" 
                      className="flex-1" 
                      onClick={handleFinalSubmit}
                      disabled={isSubmitting}
                    >
                      {isSubmitting ? "Creating Account..." : "Complete Registration"}
                      {!isSubmitting && <ArrowRight className="w-4 h-4" />}
                    </Button>
                  </div>
                </div>
              )}

              <div className="mt-6 text-center text-sm text-muted-foreground">
                Already have an account?{" "}
                <Link to="/login" className="text-primary font-medium hover:underline">
                  Sign in
                </Link>
              </div>
            </div>

            {/* Vendor Link */}
            <div className="text-center mt-6">
              <Link to="/vendor/register" className="text-sm text-muted-foreground hover:text-foreground">
                Are you a solar vendor? Register here →
              </Link>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
};

export default ConsumerRegister;