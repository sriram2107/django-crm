import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { Navbar } from "@/components/layout/Navbar";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Sun, Mail, Lock, Phone, User, ArrowRight, Building2 } from "lucide-react";
import { toast } from "sonner";

type ConsumerStep = "phone" | "otp";

// Get admin URL from environment variable
const ADMIN_URL = import.meta.env.VITE_ADMIN_URL || 'https://terrarexenergy-production.up.railway.app/en/456-admin/';

const Login = () => {
  const [loginType, setLoginType] = useState("consumer");

  const [consumerStep, setConsumerStep] = useState<ConsumerStep>("phone");
  const [phone, setPhone] = useState("");
  const [otp, setOtp] = useState("");

  const [vendorEmail, setVendorEmail] = useState("");
  const [vendorPassword, setVendorPassword] = useState("");

  const navigate = useNavigate();

  const handleSendOtp = () => {
    if (!phone.trim()) {
      toast.error("Please enter your mobile number.");
      return;
    }
    setConsumerStep("otp");
    setOtp("");
    toast.success("OTP sent (demo). Enter any 6 digits to continue.");
  };

  const handleVerifyOtp = () => {
    if (otp.trim().length !== 6) {
      toast.error("Please enter the 6-digit OTP.");
      return;
    }
    toast.success("Login successful!");
    navigate("/dashboard");
  };

  const handleVendorSignIn = () => {
    if (!vendorEmail.trim() || !vendorPassword) {
      toast.error("Please enter your email and password.");
      return;
    }
    toast.success("Login successful!");
    navigate("/vendor/dashboard");
  };

  return (
    <div className="min-h-screen bg-background">
      <Navbar />

      <main className="pt-20 min-h-[calc(100vh-80px)] flex items-center">
        <div className="container mx-auto px-4 py-12">
          <div className="max-w-md mx-auto">
            {/* Logo */}
            <div className="text-center mb-8">
              <div className="w-16 h-16 rounded-2xl gradient-solar flex items-center justify-center mx-auto mb-4 shadow-card">
                <Sun className="w-8 h-8 text-accent-foreground" />
              </div>
              <h1 className="font-display text-2xl font-bold text-foreground">Welcome Back</h1>
              <p className="text-muted-foreground mt-2">Sign in to continue to SolarMarket</p>
            </div>

            {/* Login Card */}
            <div className="bg-card rounded-2xl shadow-card border border-border p-8">
              <Tabs
                value={loginType}
                onValueChange={(value) => {
                  setLoginType(value);
                  if (value === "consumer") {
                    setConsumerStep("phone");
                    setOtp("");
                  }
                }}
              >
                <TabsList className="grid grid-cols-2 w-full mb-6">
                  <TabsTrigger value="consumer" className="gap-2">
                    <User className="w-4 h-4" />
                    Consumer
                  </TabsTrigger>
                  <TabsTrigger value="vendor" className="gap-2">
                    <Building2 className="w-4 h-4" />
                    Vendor
                  </TabsTrigger>
                </TabsList>

                <TabsContent value="consumer">
                  {consumerStep === "phone" ? (
                    <form
                      className="space-y-4"
                      onSubmit={(e) => {
                        e.preventDefault();
                        handleSendOtp();
                      }}
                    >
                      <div>
                        <Label htmlFor="phone">Mobile Number</Label>
                        <div className="relative mt-2">
                          <Phone className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
                          <Input
                            id="phone"
                            type="tel"
                            placeholder="+91 98765 43210"
                            className="pl-11"
                            value={phone}
                            onChange={(e) => setPhone(e.target.value)}
                            autoComplete="tel"
                          />
                        </div>
                      </div>

                      <Button variant="gradient" className="w-full" size="lg" type="submit">
                        Send OTP
                        <ArrowRight className="w-4 h-4" />
                      </Button>
                    </form>
                  ) : (
                    <form
                      className="space-y-4"
                      onSubmit={(e) => {
                        e.preventDefault();
                        handleVerifyOtp();
                      }}
                    >
                      <div>
                        <Label htmlFor="otp">Enter OTP</Label>
                        <div className="relative mt-2">
                          <Lock className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
                          <Input
                            id="otp"
                            inputMode="numeric"
                            placeholder="6-digit OTP"
                            className="pl-11"
                            value={otp}
                            onChange={(e) => setOtp(e.target.value.replace(/\D/g, "").slice(0, 6))}
                            autoComplete="one-time-code"
                          />
                        </div>
                        <p className="text-xs text-muted-foreground mt-2">
                          Demo: enter any 6 digits to proceed.
                        </p>
                      </div>

                      <Button variant="gradient" className="w-full" size="lg" type="submit">
                        Verify & Continue
                        <ArrowRight className="w-4 h-4" />
                      </Button>

                      <div className="text-center">
                        <button
                          type="button"
                          className="text-sm text-primary hover:underline"
                          onClick={() => {
                            setConsumerStep("phone");
                            setOtp("");
                          }}
                        >
                          Change mobile number
                        </button>
                      </div>
                    </form>
                  )}
                </TabsContent>

                <TabsContent value="vendor">
                  <form
                    className="space-y-4"
                    onSubmit={(e) => {
                      e.preventDefault();
                      handleVendorSignIn();
                    }}
                  >
                    <div>
                      <Label htmlFor="email">Email Address</Label>
                      <div className="relative mt-2">
                        <Mail className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
                        <Input
                          id="email"
                          type="email"
                          placeholder="vendor@company.com"
                          className="pl-11"
                          value={vendorEmail}
                          onChange={(e) => setVendorEmail(e.target.value)}
                          autoComplete="email"
                        />
                      </div>
                    </div>

                    <div>
                      <Label htmlFor="password">Password</Label>
                      <div className="relative mt-2">
                        <Lock className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
                        <Input
                          id="password"
                          type="password"
                          placeholder="••••••••"
                          className="pl-11"
                          value={vendorPassword}
                          onChange={(e) => setVendorPassword(e.target.value)}
                          autoComplete="current-password"
                        />
                      </div>
                    </div>

                    <div className="flex justify-end">
                      <Link to="/forgot-password" className="text-sm text-primary hover:underline">
                        Forgot password?
                      </Link>
                    </div>

                    <Button variant="gradient" className="w-full" size="lg" type="submit">
                      Sign In
                      <ArrowRight className="w-4 h-4" />
                    </Button>
                  </form>
                </TabsContent>
              </Tabs>

              <div className="mt-6 text-center text-sm text-muted-foreground">
                Don't have an account?{" "}
                <Link to="/register" className="text-primary font-medium hover:underline">
                  Sign up
                </Link>
                {" "}or{" "}
                <Link to="/vendor/register" className="text-primary font-medium hover:underline">
                  Register as Vendor
                </Link>
              </div>
            </div>

            {/* Admin Login Link - Opens backend admin in new tab */}
            <div className="text-center mt-6">
              <a 
                href={ADMIN_URL} 
                target="_blank" 
                rel="noopener noreferrer"
                className="text-sm text-muted-foreground hover:text-foreground"
              >
                Admin Login →
              </a>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
};

export default Login;