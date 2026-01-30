import { useState } from "react";
import { Link } from "react-router-dom";
import { Navbar } from "@/components/layout/Navbar";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Badge } from "@/components/ui/badge";
import { Progress } from "@/components/ui/progress";
import {
  LayoutDashboard, FileText, Sun, Calculator, Settings, Clock, ChevronRight,
  Zap, IndianRupee, Leaf, Calendar, MapPin, Phone, Mail, User, ArrowRight,
  Eye, Star, MessageSquare, CheckCircle2, AlertCircle, Building2
} from "lucide-react";

const mockEnquiries = [
  {
    id: 1,
    vendorName: "SunPower Solutions",
    systemSize: "5 kW",
    status: "contacted",
    date: "2024-01-05",
    quotedPrice: "₹2,45,000",
    subsidyApplied: true,
  },
  {
    id: 2,
    vendorName: "GreenTech Energy",
    systemSize: "5 kW",
    status: "submitted",
    date: "2024-01-04",
    quotedPrice: "Pending",
    subsidyApplied: true,
  },
  {
    id: 3,
    vendorName: "Solar India Pvt Ltd",
    systemSize: "5 kW",
    status: "closed",
    date: "2024-01-02",
    quotedPrice: "₹2,68,000",
    subsidyApplied: true,
  },
];

const mockCalculations = [
  {
    id: 1,
    date: "2024-01-05",
    monthlyBill: "₹4,500",
    systemSize: "5 kW",
    estimatedCost: "₹2,75,000",
    netCost: "₹1,97,000",
    yearlySavings: "₹54,000",
  },
  {
    id: 2,
    date: "2024-01-03",
    monthlyBill: "₹3,000",
    systemSize: "3 kW",
    estimatedCost: "₹1,65,000",
    netCost: "₹1,05,000",
    yearlySavings: "₹36,000",
  },
];

const statusColors: Record<string, string> = {
  submitted: "bg-blue-100 text-blue-700",
  contacted: "bg-yellow-100 text-yellow-700",
  quoted: "bg-purple-100 text-purple-700",
  closed: "bg-gray-100 text-gray-700",
  completed: "bg-green-100 text-green-700",
};

const statusLabels: Record<string, string> = {
  submitted: "Submitted",
  contacted: "Vendor Contacted",
  quoted: "Quote Received",
  closed: "Closed",
  completed: "Installation Done",
};

const ConsumerDashboard = () => {
  const [activeTab, setActiveTab] = useState("overview");

  return (
    <div className="min-h-screen bg-muted/30">
      <Navbar />

      <main className="pt-20">
        <div className="container mx-auto px-4 py-8">
          {/* Header */}
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-8">
            <div>
              <h1 className="font-display text-2xl md:text-3xl font-bold text-foreground">
                My Dashboard
              </h1>
              <p className="text-muted-foreground mt-1">
                Welcome back, Rajesh Kumar
              </p>
            </div>
            <div className="flex gap-3">
              <Button variant="outline" asChild>
                <Link to="/profile">
                  <Settings className="w-4 h-4 mr-2" />
                  Profile Settings
                </Link>
              </Button>
              <Button variant="gradient" asChild>
                <Link to="/calculator">
                  <Calculator className="w-4 h-4 mr-2" />
                  New Calculation
                </Link>
              </Button>
            </div>
          </div>

          {/* Stats Cards */}
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
            <Card>
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-muted-foreground">Active Enquiries</p>
                    <p className="text-2xl font-bold text-foreground mt-1">3</p>
                    <p className="text-xs text-solar-green flex items-center mt-1">
                      <CheckCircle2 className="w-3 h-3 mr-1" /> 1 quote received
                    </p>
                  </div>
                  <div className="w-12 h-12 rounded-xl bg-primary/10 flex items-center justify-center">
                    <FileText className="w-6 h-6 text-primary" />
                  </div>
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-muted-foreground">Recommended Size</p>
                    <p className="text-2xl font-bold text-foreground mt-1">5 kW</p>
                    <p className="text-xs text-muted-foreground mt-1">Based on ₹4,500/mo bill</p>
                  </div>
                  <div className="w-12 h-12 rounded-xl bg-solar-cyan/10 flex items-center justify-center">
                    <Sun className="w-6 h-6 text-solar-cyan" />
                  </div>
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-muted-foreground">Potential Savings</p>
                    <p className="text-2xl font-bold text-foreground mt-1">₹54K</p>
                    <p className="text-xs text-muted-foreground mt-1">Per year estimate</p>
                  </div>
                  <div className="w-12 h-12 rounded-xl bg-solar-green/10 flex items-center justify-center">
                    <IndianRupee className="w-6 h-6 text-solar-green" />
                  </div>
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-muted-foreground">Subsidy Eligible</p>
                    <p className="text-2xl font-bold text-foreground mt-1">₹78K</p>
                    <p className="text-xs text-solar-green flex items-center mt-1">
                      <CheckCircle2 className="w-3 h-3 mr-1" /> PM Surya Ghar
                    </p>
                  </div>
                  <div className="w-12 h-12 rounded-xl bg-solar-teal/10 flex items-center justify-center">
                    <Leaf className="w-6 h-6 text-solar-teal" />
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Tabs Content */}
          <Tabs value={activeTab} onValueChange={setActiveTab}>
            <TabsList className="mb-6">
              <TabsTrigger value="overview" className="gap-2">
                <LayoutDashboard className="w-4 h-4" />
                Overview
              </TabsTrigger>
              <TabsTrigger value="enquiries" className="gap-2">
                <FileText className="w-4 h-4" />
                My Enquiries
              </TabsTrigger>
              <TabsTrigger value="calculations" className="gap-2">
                <Calculator className="w-4 h-4" />
                Saved Calculations
              </TabsTrigger>
              <TabsTrigger value="profile" className="gap-2">
                <User className="w-4 h-4" />
                Profile
              </TabsTrigger>
            </TabsList>

            {/* Overview Tab */}
            <TabsContent value="overview">
              <div className="grid lg:grid-cols-2 gap-6">
                {/* Recent Enquiries */}
                <Card>
                  <CardHeader className="flex flex-row items-center justify-between">
                    <div>
                      <CardTitle>Recent Enquiries</CardTitle>
                      <CardDescription>Track your vendor requests</CardDescription>
                    </div>
                    <Button variant="ghost" size="sm" onClick={() => setActiveTab("enquiries")}>
                      View All <ChevronRight className="w-4 h-4" />
                    </Button>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-4">
                      {mockEnquiries.slice(0, 2).map((enquiry) => (
                        <div key={enquiry.id} className="flex items-center justify-between p-3 rounded-lg bg-muted/50 hover:bg-muted transition-colors">
                          <div className="flex items-center gap-3">
                            <div className="w-10 h-10 rounded-full bg-primary/10 flex items-center justify-center">
                              <Building2 className="w-5 h-5 text-primary" />
                            </div>
                            <div>
                              <p className="font-medium text-foreground">{enquiry.vendorName}</p>
                              <p className="text-sm text-muted-foreground">
                                {enquiry.systemSize} • {enquiry.quotedPrice}
                              </p>
                            </div>
                          </div>
                          <Badge className={statusColors[enquiry.status]}>
                            {statusLabels[enquiry.status]}
                          </Badge>
                        </div>
                      ))}
                    </div>
                  </CardContent>
                </Card>

                {/* Quick Actions */}
                <Card>
                  <CardHeader>
                    <CardTitle>Quick Actions</CardTitle>
                    <CardDescription>Get started with solar</CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="grid grid-cols-2 gap-3">
                      <Button variant="outline" className="h-auto py-4 flex-col gap-2" asChild>
                        <Link to="/calculator">
                          <Calculator className="w-5 h-5 text-primary" />
                          <span className="text-sm">Calculate Savings</span>
                        </Link>
                      </Button>
                      <Button variant="outline" className="h-auto py-4 flex-col gap-2" asChild>
                        <Link to="/vendors">
                          <Building2 className="w-5 h-5 text-solar-cyan" />
                          <span className="text-sm">Find Vendors</span>
                        </Link>
                      </Button>
                      <Button variant="outline" className="h-auto py-4 flex-col gap-2" asChild>
                        <Link to="/learn#subsidies">
                          <IndianRupee className="w-5 h-5 text-solar-green" />
                          <span className="text-sm">Check Subsidy</span>
                        </Link>
                      </Button>
                      <Button variant="outline" className="h-auto py-4 flex-col gap-2" asChild>
                        <Link to="/learn">
                          <Sun className="w-5 h-5 text-solar-teal" />
                          <span className="text-sm">Learn Solar</span>
                        </Link>
                      </Button>
                    </div>

                    {/* Subsidy Info Card */}
                    <div className="mt-6 p-4 rounded-xl bg-gradient-to-br from-solar-green/10 to-primary/10 border border-solar-green/20">
                      <div className="flex items-center gap-3">
                        <div className="w-10 h-10 rounded-full bg-solar-green flex items-center justify-center">
                          <Leaf className="w-5 h-5 text-white" />
                        </div>
                        <div>
                          <p className="font-medium text-foreground">PM Surya Ghar Yojana</p>
                          <p className="text-sm text-muted-foreground">You're eligible for ₹78,000 subsidy</p>
                        </div>
                      </div>
                      <Button variant="outline" size="sm" className="mt-4 w-full" asChild>
                        <Link to="/learn#subsidies">Learn More</Link>
                      </Button>
                    </div>
                  </CardContent>
                </Card>
              </div>
            </TabsContent>

            {/* Enquiries Tab */}
            <TabsContent value="enquiries">
              <Card>
                <CardHeader className="flex flex-row items-center justify-between">
                  <div>
                    <CardTitle>My Enquiries</CardTitle>
                    <CardDescription>Track all your vendor requests and quotes</CardDescription>
                  </div>
                  <Button variant="gradient" asChild>
                    <Link to="/vendors">
                      Request New Quote <ArrowRight className="w-4 h-4 ml-2" />
                    </Link>
                  </Button>
                </CardHeader>
                <CardContent>
                  <div className="space-y-4">
                    {mockEnquiries.map((enquiry) => (
                      <div key={enquiry.id} className="p-4 rounded-xl border bg-card hover:shadow-md transition-shadow">
                        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                          <div className="flex items-center gap-4">
                            <div className="w-12 h-12 rounded-full bg-primary/10 flex items-center justify-center shrink-0">
                              <Building2 className="w-6 h-6 text-primary" />
                            </div>
                            <div>
                              <p className="font-medium text-foreground">{enquiry.vendorName}</p>
                              <div className="flex flex-wrap gap-x-4 gap-y-1 text-sm text-muted-foreground mt-1">
                                <span className="flex items-center gap-1">
                                  <Sun className="w-3 h-3" /> {enquiry.systemSize}
                                </span>
                                <span className="flex items-center gap-1">
                                  <Calendar className="w-3 h-3" /> {enquiry.date}
                                </span>
                                <span className="flex items-center gap-1">
                                  <IndianRupee className="w-3 h-3" /> {enquiry.quotedPrice}
                                </span>
                              </div>
                            </div>
                          </div>
                          <div className="flex items-center gap-3 ml-16 sm:ml-0">
                            <Badge className={statusColors[enquiry.status]}>
                              {statusLabels[enquiry.status]}
                            </Badge>
                            <Button variant="outline" size="sm">
                              <MessageSquare className="w-4 h-4 mr-1" /> Chat
                            </Button>
                          </div>
                        </div>

                        {enquiry.status === "contacted" && (
                          <div className="mt-4 p-3 rounded-lg bg-yellow-50 border border-yellow-200">
                            <p className="text-sm text-yellow-800 flex items-center gap-2">
                              <AlertCircle className="w-4 h-4" />
                              Vendor will contact you within 24 hours
                            </p>
                          </div>
                        )}
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            </TabsContent>

            {/* Calculations Tab */}
            <TabsContent value="calculations">
              <Card>
                <CardHeader className="flex flex-row items-center justify-between">
                  <div>
                    <CardTitle>Saved Calculations</CardTitle>
                    <CardDescription>Your previous solar calculations</CardDescription>
                  </div>
                  <Button variant="gradient" asChild>
                    <Link to="/calculator">
                      New Calculation <ArrowRight className="w-4 h-4 ml-2" />
                    </Link>
                  </Button>
                </CardHeader>
                <CardContent>
                  <div className="space-y-4">
                    {mockCalculations.map((calc) => (
                      <div key={calc.id} className="p-4 rounded-xl border bg-card hover:shadow-md transition-shadow">
                        <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
                          <div className="flex items-center gap-4">
                            <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-primary/20 to-solar-cyan/20 flex items-center justify-center shrink-0">
                              <Calculator className="w-6 h-6 text-primary" />
                            </div>
                            <div>
                              <p className="font-medium text-foreground">
                                {calc.systemSize} System Calculation
                              </p>
                              <p className="text-sm text-muted-foreground">
                                <Calendar className="w-3 h-3 inline mr-1" /> {calc.date}
                              </p>
                            </div>
                          </div>
                          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                            <div>
                              <p className="text-muted-foreground">Monthly Bill</p>
                              <p className="font-medium">{calc.monthlyBill}</p>
                            </div>
                            <div>
                              <p className="text-muted-foreground">Net Cost</p>
                              <p className="font-medium text-primary">{calc.netCost}</p>
                            </div>
                            <div>
                              <p className="text-muted-foreground">Yearly Savings</p>
                              <p className="font-medium text-solar-green">{calc.yearlySavings}</p>
                            </div>
                            <div>
                              <Button variant="outline" size="sm" className="w-full" asChild>
                                <Link to="/vendors">Get Quotes</Link>
                              </Button>
                            </div>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            </TabsContent>

            {/* Profile Tab */}
            <TabsContent value="profile">
              <div className="grid lg:grid-cols-3 gap-6">
                {/* Profile Info */}
                <Card className="lg:col-span-2">
                  <CardHeader>
                    <CardTitle>Profile Information</CardTitle>
                    <CardDescription>Your account details</CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-6">
                      <div className="flex items-center gap-4">
                        <div className="w-16 h-16 rounded-full bg-primary/10 flex items-center justify-center">
                          <User className="w-8 h-8 text-primary" />
                        </div>
                        <div>
                          <p className="text-lg font-medium text-foreground">Rajesh Kumar</p>
                          <p className="text-sm text-muted-foreground">Individual Account</p>
                        </div>
                      </div>

                      <div className="grid md:grid-cols-2 gap-4">
                        <div className="p-4 rounded-lg bg-muted/50">
                          <p className="text-sm text-muted-foreground mb-1">Mobile Number</p>
                          <p className="font-medium flex items-center gap-2">
                            <Phone className="w-4 h-4" /> +91 98765 43210
                            <CheckCircle2 className="w-4 h-4 text-solar-green" />
                          </p>
                        </div>
                        <div className="p-4 rounded-lg bg-muted/50">
                          <p className="text-sm text-muted-foreground mb-1">Email</p>
                          <p className="font-medium flex items-center gap-2">
                            <Mail className="w-4 h-4" /> rajesh@example.com
                            <CheckCircle2 className="w-4 h-4 text-solar-green" />
                          </p>
                        </div>
                        <div className="p-4 rounded-lg bg-muted/50">
                          <p className="text-sm text-muted-foreground mb-1">Location</p>
                          <p className="font-medium flex items-center gap-2">
                            <MapPin className="w-4 h-4" /> Mumbai, Maharashtra
                          </p>
                        </div>
                        <div className="p-4 rounded-lg bg-muted/50">
                          <p className="text-sm text-muted-foreground mb-1">Member Since</p>
                          <p className="font-medium flex items-center gap-2">
                            <Calendar className="w-4 h-4" /> January 2024
                          </p>
                        </div>
                      </div>

                      <Button variant="outline">
                        <Settings className="w-4 h-4 mr-2" /> Edit Profile
                      </Button>
                    </div>
                  </CardContent>
                </Card>

                {/* Electricity Details */}
                <Card>
                  <CardHeader>
                    <CardTitle>Electricity Details</CardTitle>
                    <CardDescription>Your consumption data</CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-4">
                      <div className="p-4 rounded-lg bg-muted/50">
                        <p className="text-sm text-muted-foreground mb-1">DISCOM</p>
                        <p className="font-medium">MSEDCL</p>
                      </div>
                      <div className="p-4 rounded-lg bg-muted/50">
                        <p className="text-sm text-muted-foreground mb-1">Connection Load</p>
                        <p className="font-medium">5 kW</p>
                      </div>
                      <div className="p-4 rounded-lg bg-muted/50">
                        <p className="text-sm text-muted-foreground mb-1">Phase</p>
                        <p className="font-medium">Single Phase</p>
                      </div>
                      <div className="p-4 rounded-lg bg-muted/50">
                        <p className="text-sm text-muted-foreground mb-1">Avg. Monthly Units</p>
                        <p className="font-medium">450 kWh</p>
                      </div>

                      <div className="p-3 rounded-lg bg-solar-green/10 border border-solar-green/20">
                        <p className="text-sm text-solar-green font-medium flex items-center gap-2">
                          <CheckCircle2 className="w-4 h-4" /> Subsidy Eligible
                        </p>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </div>
            </TabsContent>
          </Tabs>
        </div>
      </main>
    </div>
  );
};

export default ConsumerDashboard;
